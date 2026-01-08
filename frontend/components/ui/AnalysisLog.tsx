"use client";

import { useEffect, useRef } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { GlassCard } from "./GlassCard";
import { cn } from "@/lib/utils";
import { AlertCircle, CheckCircle2, Terminal } from "lucide-react";

interface LogEntry {
    id: string;
    timestamp: number;
    type: "info" | "success" | "warning" | "error" | "thinking";
    message: string;
}

export const AnalysisLog = ({ logs }: { logs: LogEntry[] }) => {
    const scrollRef = useRef<HTMLDivElement>(null);

    useEffect(() => {
        if (scrollRef.current) {
            scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
        }
    }, [logs]);

    return (
        <GlassCard className="flex h-full flex-col bg-black/40">
            <div className="border-b border-white/5 bg-white/5 px-4 py-3">
                <div className="flex items-center gap-2 text-xs font-medium uppercase tracking-widest text-silver">
                    <Terminal className="h-4 w-4 text-cyan" />
                    Reasoning Engine
                </div>
            </div>

            <div ref={scrollRef} className="flex-1 overflow-y-auto p-4 font-mono text-xs space-y-3 scrollbar-thin scrollbar-track-transparent scrollbar-thumb-white/10">
                <AnimatePresence initial={false}>
                    {logs.filter(log => log && log.type).map((log) => (
                        <motion.div
                            key={log.id}
                            initial={{ opacity: 0, x: -10 }}
                            animate={{ opacity: 1, x: 0 }}
                            className={cn(
                                "flex gap-3",
                                log.type === "thinking" && "animate-pulse"
                            )}
                        >
                            <div className="shrink-0 pt-0.5">
                                {log.type === "success" && <CheckCircle2 className="h-3.5 w-3.5 text-green-500" />}
                                {log.type === "warning" && <AlertCircle className="h-3.5 w-3.5 text-orange-500" />}
                                {log.type === "error" && <AlertCircle className="h-3.5 w-3.5 text-red-500" />}
                                {(log.type === "info" || log.type === "thinking") && (
                                    <div className="h-3.5 w-3.5 rounded-full border border-white/20 bg-white/5 text-[8px] flex items-center justify-center text-silver">
                                        i
                                    </div>
                                )}
                            </div>
                            <div className="space-y-1">
                                <p className={cn(
                                    "leading-relaxed",
                                    log.type === "thinking" ? "text-cyan" : "text-silver"
                                )}>
                                    {log.message}
                                </p>
                                <p className="text-[10px] text-white/20">
                                    T+{log.timestamp.toFixed(3)}s
                                </p>
                            </div>
                        </motion.div>
                    ))}
                </AnimatePresence>

                {/* Cursor blink at the end */}
                <div className="h-4 w-2 animate-pulse bg-cyan" />
            </div>
        </GlassCard>
    );
};
