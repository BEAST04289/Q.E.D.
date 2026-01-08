import { GlassCard } from "./GlassCard";

interface ChalkboardOverlayProps {
    equation: string;
    params: Record<string, any>;
}

export function ChalkboardOverlay({ equation, params }: ChalkboardOverlayProps) {
    return (
        <GlassCard className="p-4 bg-black/60 backdrop-blur-md border border-white/10 rounded-xl">
            <div className="font-serif text-2xl text-[#66FCF1] mb-2">
                $${equation}$$
            </div>
            <div className="text-sm font-mono text-gray-400 space-y-1">
                {Object.entries(params).map(([key, value]) => (
                    <div key={key}>
                        <span className="text-[#45A29E]">{key}:</span> {String(value)}
                    </div>
                ))}
            </div>
        </GlassCard>
    );
}
