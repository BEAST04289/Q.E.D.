"use client";

import { motion } from "framer-motion";
import { Play, Pause, RefreshCw } from "lucide-react";
import { useState, useRef, useEffect } from "react";
import { cn } from "@/lib/utils";

interface SplitScreenProps {
    realVideoUrl: string;
    simVideoUrl: string;
    score?: number;
}

export function SplitScreen({ realVideoUrl, simVideoUrl, score }: SplitScreenProps) {
    const [isPlaying, setIsPlaying] = useState(false);
    const realVideoRef = useRef<HTMLVideoElement>(null);
    const simVideoRef = useRef<HTMLVideoElement>(null);

    const togglePlay = () => {
        if (isPlaying) {
            realVideoRef.current?.pause();
            simVideoRef.current?.pause();
        } else {
            realVideoRef.current?.play();
            simVideoRef.current?.play();
        }
        setIsPlaying(!isPlaying);
    };

    // Sync logic
    const handleSeek = (e: any) => {
        const time = e.target.currentTime;
        if (simVideoRef.current && Math.abs(simVideoRef.current.currentTime - time) > 0.1) {
            simVideoRef.current.currentTime = time;
        }
        if (realVideoRef.current && Math.abs(realVideoRef.current.currentTime - time) > 0.1) {
            realVideoRef.current.currentTime = time;
        }
    }

    return (
        <div className="w-full max-w-6xl mx-auto space-y-8 animate-fade-in">
            {/* Header */}
            <div className="flex items-center justify-between">
                <div>
                    <h2 className="text-2xl font-bold tracking-tight">Q.E.D. Verification</h2>
                    <div className="flex items-center gap-2 text-sm text-muted-foreground">
                        <span className="w-2 h-2 rounded-full bg-green-500 animate-pulse" />
                        Live Comparison Mode
                    </div>
                </div>

                {score && (
                    <div className="flex flex-col items-end">
                        <span className="text-xs uppercase tracking-wider text-muted-foreground">Accuracy Score</span>
                        <span className={cn(
                            "text-3xl font-mono font-bold",
                            score > 0.9 ? "text-green-400" : "text-yellow-400"
                        )}>
                            {(score * 100).toFixed(1)}%
                        </span>
                    </div>
                )}
            </div>

            {/* Video Grid */}
            <div className="grid grid-cols-2 gap-4 relative">
                {/* Real Video */}
                <div className="relative group rounded-xl overflow-hidden border border-white/10 bg-black/50 aspect-video">
                    <div className="absolute top-4 left-4 z-10 bg-black/60 backdrop-blur-md px-3 py-1 rounded-full text-xs font-medium border border-white/10">
                        REALITY
                    </div>
                    <video
                        ref={realVideoRef}
                        src={realVideoUrl}
                        className="w-full h-full object-contain"
                        onTimeUpdate={handleSeek}
                        loop
                        muted
                        playsInline
                    />
                </div>

                {/* Sim Video */}
                <div className="relative group rounded-xl overflow-hidden border border-white/10 bg-black/50 aspect-video">
                    <div className="absolute top-4 left-4 z-10 bg-primary/20 backdrop-blur-md text-primary px-3 py-1 rounded-full text-xs font-medium border border-primary/20">
                        SIMULATION (AI)
                    </div>
                    <video
                        ref={simVideoRef}
                        src={simVideoUrl}
                        className="w-full h-full object-contain"
                        loop
                        muted
                        playsInline
                    />
                </div>

                {/* Center Controls */}
                <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 z-20">
                    <button
                        onClick={togglePlay}
                        className="w-16 h-16 rounded-full bg-white text-black flex items-center justify-center hover:scale-105 transition-transform shadow-[0_0_40px_-10px_rgba(255,255,255,0.5)]"
                    >
                        {isPlaying ? <Pause className="fill-current" /> : <Play className="fill-current ml-1" />}
                    </button>
                </div>
            </div>

            {/* Playback Bar (Simple) */}
            <div className="h-1 w-full bg-secondary rounded-full overflow-hidden">
                {/* Progress bar logic would go here */}
            </div>
        </div>
    );
}
