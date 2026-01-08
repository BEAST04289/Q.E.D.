"use client";

import { useRef, useState, useEffect } from "react";
import { motion } from "framer-motion";
import { Play, Pause, RefreshCw, Maximize2 } from "lucide-react";
import { GlassCard } from "./GlassCard";
import { cn } from "@/lib/utils";

interface SplitScreenProps {
    realVideoSrc: string;
    simVideoSrc: string;
    onTimeUpdate?: (time: number) => void;
    className?: string;
}

// Static placeholder for missing real video
const StaticPlaceholder = ({ label }: { label: string }) => (
    <div className="absolute inset-0 flex flex-col items-center justify-center bg-void pl-[50%]">
        <div className="flex flex-col items-center">
            <div className="flex items-center gap-1 mb-4 opacity-30">
                {Array.from({ length: 5 }).map((_, i) => (
                    <div key={i} className="h-8 w-1 bg-silver rounded-full animate-pulse" style={{ animationDelay: `${i * 0.1}s` }} />
                ))}
            </div>
            <div className="text-xs font-mono uppercase tracking-widest text-silver/50">
                {label}
            </div>
            <div className="text-[10px] text-white/20 mt-2">Waiting for Input</div>
        </div>
    </div>
);

// Dynamic Canvas-based Pendulum Simulation
const PendulumSimulation = ({ time, label }: { time: number; label: string }) => {
    const canvasRef = useRef<HTMLCanvasElement>(null);

    useEffect(() => {
        const canvas = canvasRef.current;
        if (!canvas) return;
        const ctx = canvas.getContext('2d');
        if (!ctx) return;

        // Physics Constants
        const length = 150; // pixels
        const origin = { x: canvas.width / 2, y: 50 };
        const thetaMax = Math.PI / 4; // 45 degrees
        const period = 2.0; // seconds
        const theta = thetaMax * Math.cos((2 * Math.PI / period) * time);

        // Draw Frame
        ctx.clearRect(0, 0, canvas.width, canvas.height);

        const bobX = origin.x + length * Math.sin(theta);
        const bobY = origin.y + length * Math.cos(theta);

        // String
        ctx.beginPath();
        ctx.moveTo(origin.x, origin.y);
        ctx.lineTo(bobX, bobY);
        ctx.strokeStyle = '#66FCF1'; // Cyan
        ctx.lineWidth = 2;
        ctx.stroke();

        // Pivot
        ctx.beginPath();
        ctx.arc(origin.x, origin.y, 4, 0, Math.PI * 2);
        ctx.fillStyle = '#C5C6C7'; // Silver
        ctx.fill();

        // Bob
        ctx.beginPath();
        ctx.arc(bobX, bobY, 12, 0, Math.PI * 2);
        ctx.fillStyle = '#66FCF1'; // Cyan
        ctx.shadowColor = '#66FCF1';
        ctx.shadowBlur = 10;
        ctx.fill();
        ctx.shadowBlur = 0;

    }, [time]);

    return (
        <div className="absolute inset-0 bg-black/80 flex flex-col items-center justify-center">
            <canvas ref={canvasRef} width={300} height={250} className="w-full h-full object-contain" />
            <div className="absolute bottom-12 text-xs font-mono uppercase tracking-widest text-cyan">
                {label}
            </div>
            <div className="absolute bottom-8 text-[10px] text-cyan/50">
                Digital Twin (Canvas)
            </div>
        </div>
    );
};

export const SplitScreen = ({ realVideoSrc, simVideoSrc, onTimeUpdate, className }: SplitScreenProps) => {
    const [isPlaying, setIsPlaying] = useState(false);
    const [sliderPosition, setSliderPosition] = useState(50); // percentage
    const [duration, setDuration] = useState(10); // Default duration for placeholder
    const [currentTime, setCurrentTime] = useState(0);
    // Start with placeholders visible - videos will reveal themselves when loaded
    const [realVideoLoaded, setRealVideoLoaded] = useState(false);
    const [simVideoLoaded, setSimVideoLoaded] = useState(false);

    const realVideoRef = useRef<HTMLVideoElement>(null);
    const simVideoRef = useRef<HTMLVideoElement>(null);
    const containerRef = useRef<HTMLDivElement>(null);
    const animationRef = useRef<number | null>(null);

    const isDemoMode = !realVideoLoaded || !simVideoLoaded;

    const togglePlay = () => {
        if (isDemoMode) {
            // Demo mode: simulate playback
            if (isPlaying) {
                if (animationRef.current) {
                    cancelAnimationFrame(animationRef.current);
                    animationRef.current = null;
                }
            } else {
                const startTime = performance.now();
                const startValue = currentTime;
                const animate = (now: number) => {
                    const elapsed = (now - startTime) / 1000;
                    const newTime = (startValue + elapsed) % duration;
                    setCurrentTime(newTime);
                    if (onTimeUpdate) onTimeUpdate(newTime);
                    animationRef.current = requestAnimationFrame(animate);
                };
                animationRef.current = requestAnimationFrame(animate);
            }
            setIsPlaying(!isPlaying);
            return;
        }

        if (!realVideoRef.current || !simVideoRef.current) return;

        if (isPlaying) {
            realVideoRef.current.pause();
            simVideoRef.current.pause();
        } else {
            realVideoRef.current.play();
            simVideoRef.current.play();
        }
        setIsPlaying(!isPlaying);
    };

    const handleTimeUpdate = () => {
        if (!realVideoRef.current) return;
        setCurrentTime(realVideoRef.current.currentTime);
        if (onTimeUpdate) onTimeUpdate(realVideoRef.current.currentTime);

        // Sync simulation video (rough sync)
        if (simVideoRef.current && Math.abs(simVideoRef.current.currentTime - realVideoRef.current.currentTime) > 0.1) {
            simVideoRef.current.currentTime = realVideoRef.current.currentTime;
        }
    };

    const handleSliderChange = (e: React.MouseEvent<HTMLDivElement> | React.TouchEvent<HTMLDivElement>) => {
        if (!containerRef.current) return;
        const rect = containerRef.current.getBoundingClientRect();
        const x = 'touches' in e ? e.touches[0].clientX : e.clientX;
        const pos = ((x - rect.left) / rect.width) * 100;
        setSliderPosition(Math.min(100, Math.max(0, pos)));
    };

    useEffect(() => {
        if (!realVideoRef.current) return;
        realVideoRef.current.onloadedmetadata = () => setDuration(realVideoRef.current!.duration);
    }, []);

    // Cleanup animation on unmount
    useEffect(() => {
        return () => {
            if (animationRef.current) {
                cancelAnimationFrame(animationRef.current);
            }
        };
    }, []);

    return (
        <GlassCard className={cn("flex flex-col overflow-hidden", className)}>
            {/* Video Container */}
            <div
                ref={containerRef}
                className="relative aspect-video w-full cursor-col-resize overflow-hidden bg-black"
                onMouseMove={(e) => e.buttons === 1 && handleSliderChange(e)}
                onTouchMove={handleSliderChange}
                onClick={handleSliderChange}
            >
                {/* Real Video (Background) - hidden until loaded */}
                <video
                    ref={realVideoRef}
                    src={realVideoSrc}
                    className="absolute inset-0 h-full w-full object-contain"
                    style={{ display: realVideoLoaded ? 'block' : 'none' }}
                    onTimeUpdate={handleTimeUpdate}
                    onEnded={() => setIsPlaying(false)}
                    onLoadedData={() => setRealVideoLoaded(true)}
                    loop
                    muted
                />
                {/* Placeholder shown when video hasn't loaded */}
                {!realVideoLoaded && <StaticPlaceholder label="GROUND TRUTH" />}

                {/* Comparison Overlay (Simulation) */}
                <div
                    className="absolute inset-0 overflow-hidden border-r-2 border-cyan shadow-[0_0_20px_rgba(102,252,241,0.5)]"
                    style={{ width: `${sliderPosition}%` }}
                >
                    {/* Sim Video - hidden until loaded */}
                    <video
                        ref={simVideoRef}
                        src={simVideoSrc}
                        className="absolute inset-0 h-full w-full object-contain"
                        style={{
                            display: simVideoLoaded ? 'block' : 'none',
                            width: `${10000 / sliderPosition}%`,
                            maxWidth: 'none',
                            left: 0
                        }}
                        onLoadedData={() => setSimVideoLoaded(true)}
                    />
                    {/* Placeholder shown when video hasn't loaded */}
                    {!simVideoLoaded && <PendulumSimulation time={currentTime} label="SIMULATION V1.0" />}

                    {/* Label - only show when video is loaded */}
                    {simVideoLoaded && (
                        <div className="absolute bottom-4 right-4 rounded bg-black/50 px-2 py-1 text-xs font-mono text-cyan backdrop-blur">
                            SIMULATION V1.0
                        </div>
                    )}
                </div>

                {/* Real Label */}
                <div className="absolute bottom-4 right-4 pointer-events-none rounded bg-black/50 px-2 py-1 text-xs font-mono text-white/50 backdrop-blur">
                    GROUND TRUTH
                </div>

                {/* Slider Handle */}
                <div
                    className="absolute inset-y-0 flex items-center justify-center"
                    style={{ left: `${sliderPosition}%`, transform: 'translateX(-50%)' }}
                >
                    <div className="h-8 w-8 rounded-full bg-cyan shadow-[0_0_15px_rgba(102,252,241,0.8)] flex items-center justify-center">
                        <div className="h-4 w-1 bg-void/50 rounded-full" />
                        <div className="h-4 w-1 bg-void/50 rounded-full ml-0.5" />
                    </div>
                </div>

            </div>

            {/* Controls */}
            <div className="flex h-16 items-center justify-between border-t border-white/5 bg-void/50 px-4 backdrop-blur">
                <div className="flex items-center gap-4">
                    <button
                        onClick={togglePlay}
                        className="flex h-10 w-10 items-center justify-center rounded-full bg-cyan text-void hover:bg-white hover:scale-105 transition-all"
                    >
                        {isPlaying ? <Pause className="h-5 w-5 fill-current" /> : <Play className="h-5 w-5 fill-current ml-1" />}
                    </button>

                    <div className="font-mono text-xs text-silver">
                        <span className="text-white">{currentTime.toFixed(2)}s</span> / {duration.toFixed(2)}s
                    </div>
                </div>

                <div className="flex items-center gap-2">
                    <button className="p-2 text-silver hover:text-white transition-colors">
                        <RefreshCw className="h-4 w-4" />
                    </button>
                    <button className="p-2 text-silver hover:text-white transition-colors">
                        <Maximize2 className="h-4 w-4" />
                    </button>
                </div>
            </div>
        </GlassCard>
    );
};
