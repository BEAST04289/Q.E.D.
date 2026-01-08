"use client";

import { useEffect, useState } from "react";
import { motion, useSpring, useMotionValue } from "framer-motion";

export const CursorGlow = () => {
    const [isVisible, setIsVisible] = useState(false);

    const cursorX = useMotionValue(-100);
    const cursorY = useMotionValue(-100);

    // Smooth spring animation for the glow
    const springConfig = { damping: 25, stiffness: 200 };
    const glowX = useSpring(cursorX, springConfig);
    const glowY = useSpring(cursorY, springConfig);

    useEffect(() => {
        const moveCursor = (e: MouseEvent) => {
            cursorX.set(e.clientX);
            cursorY.set(e.clientY);
            setIsVisible(true);
        };

        const hideCursor = () => setIsVisible(false);

        window.addEventListener("mousemove", moveCursor);
        window.addEventListener("mouseleave", hideCursor);

        return () => {
            window.removeEventListener("mousemove", moveCursor);
            window.removeEventListener("mouseleave", hideCursor);
        };
    }, [cursorX, cursorY]);

    return (
        <>
            {/* Large ambient glow */}
            <motion.div
                className="pointer-events-none fixed z-50 h-[600px] w-[600px] rounded-full opacity-20"
                style={{
                    background: "radial-gradient(circle, rgba(102, 252, 241, 0.15) 0%, transparent 70%)",
                    x: glowX,
                    y: glowY,
                    translateX: "-50%",
                    translateY: "-50%",
                    opacity: isVisible ? 0.3 : 0,
                }}
            />

            {/* Small bright core */}
            <motion.div
                className="pointer-events-none fixed z-50 h-4 w-4 rounded-full"
                style={{
                    background: "radial-gradient(circle, rgba(102, 252, 241, 0.8) 0%, rgba(102, 252, 241, 0.2) 50%, transparent 70%)",
                    boxShadow: "0 0 20px rgba(102, 252, 241, 0.5)",
                    x: cursorX,
                    y: cursorY,
                    translateX: "-50%",
                    translateY: "-50%",
                    opacity: isVisible ? 1 : 0,
                }}
            />
        </>
    );
};
