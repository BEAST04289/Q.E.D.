"use client";

import { useState } from "react";
import { BackgroundGrid } from "@/components/ui/BackgroundGrid";
import { VideoUploader } from "@/components/ui/VideoUploader";
import { GlassCard } from "@/components/ui/GlassCard";
import { Typewriter } from "@/components/ui/Typewriter";
import { ArrowRight, Microscope } from "lucide-react";
import Link from "next/link";
import { motion } from "framer-motion";
import { useRouter } from "next/navigation";

export default function UploadPage() {
    const [file, setFile] = useState<File | null>(null);
    const [isUploading, setIsUploading] = useState(false);
    const router = useRouter();

    const handleAnalyze = async () => {
        if (!file) return;
        setIsUploading(true);

        try {
            const formData = new FormData();
            formData.append("file", file);

            const response = await fetch("http://localhost:8000/analyze", {
                method: "POST",
                body: formData,
            });

            if (!response.ok) {
                let errorMessage = "Upload failed";
                try {
                    const errorData = await response.json();
                    errorMessage = errorData.detail || errorMessage;
                } catch {
                    const errorText = await response.text();
                    errorMessage = errorText || errorMessage;
                }
                throw new Error(errorMessage);
            }

            const data = await response.json();
            // Data structure expected: { job_id, video_url, ... }

            // Navigate to results with video URL
            router.push(`/analysis/${data.job_id}?video=${encodeURIComponent(data.video_url)}`);

        } catch (error) {
            console.error("Upload Error:", error);
            setIsUploading(false);
            // Ideally show toast error here
            alert("Failed to connect to Cortex (Backend). Is the server running?");
        }
    };

    return (
        <main className="relative min-h-screen w-full overflow-hidden bg-void text-white selection:bg-cyan/30">
            <BackgroundGrid />

            {/* Header */}
            <header className="fixed top-0 z-50 w-full border-b border-white/5 bg-void/50 backdrop-blur-md">
                <div className="container mx-auto flex h-16 items-center justify-between px-4">
                    <Link href="/" className="font-serif text-xl font-medium tracking-tight hover:text-cyan transition-colors">
                        Q.E.D.<span className="text-cyan">∎</span>
                    </Link>
                    <div className="text-xs font-mono text-silver/50">
                        SYSTEM STATUS: <span className="text-cyan">ONLINE</span>
                    </div>
                </div>
            </header>

            <div className="container relative z-10 mx-auto flex min-h-screen flex-col items-center justify-center px-4 pt-20">

                <div className="mb-12 text-center max-w-2xl">
                    <div className="mb-6 mx-auto flex h-16 w-16 items-center justify-center rounded-full bg-cyan/10 ring-1 ring-cyan/50">
                        <Microscope className="h-8 w-8 text-cyan" />
                    </div>

                    <h1 className="mb-4 font-serif text-4xl md:text-5xl">
                        Input Observation
                    </h1>

                    <div className="h-6 text-silver">
                        <Typewriter text="Upload raw footage for Multimodal Analysis..." />
                    </div>
                </div>

                <VideoUploader onFileSelect={setFile} className="mb-8" />

                {/* Analyze Button - Only visible when file selected */}
                {file && (
                    <motion.div
                        initial={{ opacity: 0, y: 10 }}
                        animate={{ opacity: 1, y: 0 }}
                        className="w-full max-w-xl"
                    >
                        <button
                            onClick={handleAnalyze}
                            disabled={isUploading}
                            className="group relative w-full overflow-hidden rounded-lg bg-cyan px-8 py-4 font-medium text-void transition-all hover:bg-white hover:shadow-[0_0_20px_rgba(255,255,255,0.3)] disabled:opacity-50 disabled:cursor-not-allowed"
                        >
                            <div className="flex items-center justify-center gap-2">
                                {isUploading ? (
                                    <>
                                        <span className="h-4 w-4 animate-spin rounded-full border-2 border-void border-t-transparent" />
                                        <span>Uploading to Cortex...</span>
                                    </>
                                ) : (
                                    <>
                                        <span>Begin Deep Think Analysis</span>
                                        <ArrowRight className="h-4 w-4 transition-transform group-hover:translate-x-1" />
                                    </>
                                )}
                            </div>
                        </button>
                    </motion.div>
                )}
            </div>
        </main>
    );
}
