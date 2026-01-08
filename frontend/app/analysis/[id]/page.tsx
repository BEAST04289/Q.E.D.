"use client";

import { useEffect, useState } from "react";
import { useParams, useSearchParams } from "next/navigation";
import { BackgroundGrid } from "@/components/ui/BackgroundGrid";
import { SplitScreen } from "@/components/ui/SplitScreen";
import { AnalysisLog } from "@/components/ui/AnalysisLog";
import { GlassCard } from "@/components/ui/GlassCard";
import { ArrowLeft, Share2, Download } from "lucide-react";
import Link from "next/link";
import Latex from "react-latex-next";
import 'katex/dist/katex.min.css';

// Mock Data for Demo
const MOCK_LOGS: any[] = [
    { id: '1', timestamp: 0.1, type: 'info', message: 'Initializing visual cortex...' },
    { id: '2', timestamp: 0.5, type: 'info', message: 'Object detected: Simple Pendulum' },
    { id: '3', timestamp: 1.2, type: 'thinking', message: 'Calculating theoretical period based on length (L=0.32m)...' },
    { id: '4', timestamp: 1.5, type: 'success', message: 'Equation derived: T = 2π√(L/g)' },
    { id: '5', timestamp: 2.1, type: 'warning', message: 'Discrepancy detected: Period is 0.88% longer than predicted.' },
    { id: '6', timestamp: 2.4, type: 'thinking', message: 'Hypothesis: Air resistance is non-negligible.' },
    { id: '7', timestamp: 2.8, type: 'success', message: 'Applied damping coefficient (c=0.02). Re-running simulation...' },
];

export default function AnalysisPage() {
    const params = useParams();
    const searchParams = useSearchParams();
    const videoUrl = searchParams.get('video');
    const [logs, setLogs] = useState<any[]>([]);

    // Simulate streaming logs
    useEffect(() => {
        let i = 0;
        const interval = setInterval(() => {
            if (i < MOCK_LOGS.length) {
                setLogs(prev => [...prev, MOCK_LOGS[i]]);
                i++;
            } else {
                clearInterval(interval);
            }
        }, 800);
        return () => clearInterval(interval);
    }, []);

    return (
        <main className="relative min-h-screen w-full overflow-hidden bg-void text-white selection:bg-cyan/30">
            <BackgroundGrid />

            {/* Header */}
            <header className="fixed top-0 z-50 w-full border-b border-white/5 bg-void/50 backdrop-blur-md">
                <div className="container mx-auto flex h-16 items-center justify-between px-4">
                    <Link href="/upload" className="flex items-center gap-2 text-sm text-silver hover:text-white transition-colors">
                        <ArrowLeft className="h-4 w-4" />
                        Back to Lab
                    </Link>
                    <div className="font-serif text-xl">
                        Analysis Report <span className="text-cyan">#{params.id}</span>
                    </div>
                    <div className="flex gap-2">
                        <button className="p-2 hover:bg-white/5 rounded-full"><Share2 className="h-4 w-4" /></button>
                        <button className="p-2 hover:bg-white/5 rounded-full"><Download className="h-4 w-4" /></button>
                    </div>
                </div>
            </header>

            <div className="container relative z-10 mx-auto grid min-h-screen pt-20 pb-8 gap-6 lg:grid-cols-3 px-4">

                {/* Main Content (Left 2 cols) */}
                <div className="lg:col-span-2 space-y-6">
                    {/* Video Player */}
                    <div className="space-y-2">
                        <div className="flex items-center justify-between">
                            <h2 className="text-sm font-medium uppercase tracking-widest text-silver">Visual Verification</h2>
                            <div className="flex items-center gap-2">
                                <span className="flex h-2 w-2 rounded-full bg-cyan animate-pulse" />
                                <span className="text-xs font-mono text-cyan">SYNC: LOCKED</span>
                            </div>
                        </div>
                        <SplitScreen
                            realVideoSrc={videoUrl || "/demo/pendulum_real.mp4"}
                            simVideoSrc="/demo/pendulum_sim.mp4"
                            className="aspect-video w-full rounded-lg border border-white/10"
                        />
                    </div>

                    {/* Metrics Grid */}
                    <div className="grid grid-cols-3 gap-4">
                        <GlassCard className="p-4">
                            <div className="text-xs text-silver uppercase tracking-wider mb-1">Period (T)</div>
                            <div className="text-2xl font-mono text-white">1.14s</div>
                            <div className="text-xs text-green-400 mt-1">+0.8% vs Theory</div>
                        </GlassCard>
                        <GlassCard className="p-4">
                            <div className="text-xs text-silver uppercase tracking-wider mb-1">Length (L)</div>
                            <div className="text-2xl font-mono text-white">0.32m</div>
                            <div className="text-xs text-silver/50">±0.01m Confidence</div>
                        </GlassCard>
                        <GlassCard className="p-4">
                            <div className="text-xs text-silver uppercase tracking-wider mb-1">Damping (c)</div>
                            <div className="text-2xl font-mono text-cyan">0.02</div>
                            <div className="text-xs text-cyan/70">Detected (Newton Moment)</div>
                        </GlassCard>
                    </div>
                </div>

                {/* Sidebar (Right col) */}
                <div className="space-y-6 flex flex-col h-[calc(100vh-140px)] sticky top-24">
                    {/* Physics Model */}
                    <GlassCard className="p-6 shrink-0">
                        <h3 className="text-sm font-medium uppercase tracking-widest text-silver mb-4">Governing Equation</h3>
                        <div className="flex items-center justify-center py-4 bg-black/20 rounded border border-white/5">
                            <Latex>{`$$T = 2\\pi\\sqrt{\\frac{L}{g}}$$`}</Latex>
                        </div>
                    </GlassCard>

                    {/* Logs */}
                    <div className="flex-1 min-h-0">
                        <AnalysisLog logs={logs} />
                    </div>
                </div>

            </div>
        </main>
    );
}
