import { cn } from "@/lib/utils";
import React from "react";

export const GlassCard = ({ children, className }: { children: React.ReactNode; className?: string }) => (
    <div className={cn(
        "relative overflow-hidden rounded-xl border border-white/10 bg-white/5 backdrop-blur-md transition-all duration-300 hover:border-cyan/50 hover:shadow-[0_0_20px_rgba(102,252,241,0.1)]",
        className
    )}>
        {children}
    </div>
);
