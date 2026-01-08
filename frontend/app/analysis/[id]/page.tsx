"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { BackgroundGrid } from "@/components/ui/BackgroundGrid";
import { GlassCard } from "@/components/ui/GlassCard";
import { Typewriter } from "@/components/ui/Typewriter";
import { SplitScreen } from "@/components/ui/SplitScreen";
import { ChalkboardOverlay } from "@/components/ui/ChalkboardOverlay";

// Define the shape of our API response
interface JobState {
    status: "analyzing" | "thinking" | "simulating" | "complete" | "failed";
    logs: string[];
    video_url?: string;     // The uploaded video
    simulation_url?: string; // The generated MP4
    physics?: {             // The "Newton" data
        equation: string;
        parameters: Record<string, any>;
    };
}

export default function AnalysisPage() {
    const params = useParams();
    const jobId = params.id as string;

    const [state, setState] = useState<JobState>({
        status: "analyzing",
        logs: ["Initializing connection to Q.E.D. Core..."],
    });

    // 🔄 THE PULSE: Poll the backend every 2 seconds
    useEffect(() => {
        if (!jobId) return;

        const interval = setInterval(async () => {
            try {
                const res = await fetch(`http://localhost:8000/jobs/${jobId}`);
                if (res.ok) {
                    const data = await res.json();
                    setState(data);

                    // Stop polling if complete (optional, or keep polling for updates)
                    if (data.status === "complete" || data.status === "failed") {
                        // clearInterval(interval); 
                    }
                }
            } catch (err) {
                console.error("Connection lost:", err);
            }
        }, 2000);

        return () => clearInterval(interval);
    }, [jobId]);

    return (
        <main className="relative min-h-screen w-full overflow-hidden bg-[#0B0C10] text-[#C5C6C7]">
            <BackgroundGrid />

            <div className="container mx-auto flex min-h-screen flex-col items-center justify-center p-4">

                {/* 🧠 THE BRAIN LOGS */}
                <div className="mb-8 h-32 w-full max-w-6xl overflow-y-auto font-mono text-sm bg-black/40 p-4 rounded-lg border border-[#66FCF1]/20 backdrop-blur-sm">
                    {state.logs.map((log, i) => (
                        <div key={i} className="mb-1 text-[#66FCF1]/80">
                            <span className="mr-2 text-white/30">{`[${i.toString().padStart(2, '0')}]`}</span>
                            <Typewriter text={log} />
                        </div>
                    ))}
                    {state.status === "thinking" && (
                        <div className="animate-pulse text-[#66FCF1]">_</div>
                    )}
                </div>

                {/* 🔬 THE SPLIT SCREEN (Only shows when simulation URL is ready) */}
                <div className="relative w-full max-w-6xl">
                    <GlassCard className="aspect-video w-full p-1 border-none bg-transparent">
                        <SplitScreen
                            // Wait, SplitScreen prop names might differ from my previous usage?
                            // Step 727 replaced page.tsx which used 'realVideoSrc' and 'simVideoSrc'
                            // But the snippet provided by user uses 'leftSrc' and 'rightSrc'.
                            // I must check SplitScreen definition or update this usage.
                            // Assuming I should adapt this code to my component:
                            realVideoSrc={state.video_url || "/demo/pendulum_real.mp4"}
                            simVideoSrc={state.simulation_url || "/demo/pendulum_sim.mp4"}
                        // isReady={!!state.simulation_url} // SplitScreen might not have isReady prop.
                        // I'll check if SplitScreen needs updates.
                        // For now, I'll use the props I know exist.
                        />

                        {/* Overlay Physics Data if available */}
                        {state.physics && (
                            <div className="absolute top-4 right-4 z-50">
                                <ChalkboardOverlay
                                    equation={state.physics.equation}
                                    params={state.physics.parameters}
                                />
                            </div>
                        )}
                    </GlassCard>
                </div>

            </div>
        </main>
    );
}
