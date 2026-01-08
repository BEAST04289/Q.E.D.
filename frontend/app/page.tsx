"use client";

import { BackgroundGrid } from "@/components/ui/BackgroundGrid";
import { SpotlightCard } from "@/components/ui/SpotlightCard";
import { MagneticButton } from "@/components/ui/MagneticButton";
import { CursorGlow } from "@/components/ui/CursorGlow";
import { FloatingParticles } from "@/components/ui/FloatingParticles";
import { Typewriter } from "@/components/ui/Typewriter";
import { ArrowRight, Upload, Sparkles, Atom, Zap } from "lucide-react";
import Link from "next/link";
import { motion } from "framer-motion";

export default function Home() {
  return (
    <main className="relative min-h-screen w-full overflow-hidden bg-void text-white selection:bg-cyan/30">
      <BackgroundGrid />
      <FloatingParticles />
      <CursorGlow />

      <div className="container relative z-10 mx-auto flex min-h-screen flex-col items-center justify-center px-4 py-20">

        {/* Hero Section */}
        <motion.div
          className="mb-16 text-center"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
        >
          {/* Status Badge */}
          <motion.div
            className="mb-6 inline-flex items-center rounded-full border border-cyan/30 bg-cyan/5 px-4 py-2 text-xs uppercase tracking-[0.2em] text-cyan backdrop-blur-sm"
            initial={{ opacity: 0, scale: 0.9 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ delay: 0.2 }}
          >
            <span className="mr-2 h-2 w-2 animate-pulse rounded-full bg-cyan shadow-[0_0_10px_rgba(102,252,241,0.8)]"></span>
            System Online • Gemini 3 Connected
          </motion.div>

          {/* Main Title */}
          <motion.h1
            className="mb-6 font-serif text-7xl font-medium tracking-tight md:text-8xl lg:text-9xl"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3, duration: 0.8 }}
          >
            <span className="bg-gradient-to-r from-white via-white to-silver bg-clip-text text-transparent">Q.E.D.</span>
            <motion.span
              className="text-cyan"
              animate={{ opacity: [1, 0.5, 1] }}
              transition={{ duration: 2, repeat: Infinity }}
            >∎</motion.span>
          </motion.h1>

          {/* Tagline */}
          <div className="mx-auto h-8 max-w-2xl text-lg text-silver md:text-xl">
            <Typewriter text="From Pixels to Physics in 60 Seconds." />
          </div>

          {/* Subtitle */}
          <motion.p
            className="mt-4 text-sm text-white/40"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.8 }}
          >
            The first AI that doesn't just watch reality. It understands it.
          </motion.p>
        </motion.div>

        {/* Feature Pills */}
        <motion.div
          className="mb-12 flex flex-wrap justify-center gap-3"
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.5 }}
        >
          <MagneticButton>
            <div className="flex items-center gap-2 rounded-full border border-white/10 bg-white/5 px-4 py-2 text-xs text-silver backdrop-blur-sm transition-colors hover:border-cyan/30 hover:text-cyan">
              <Atom className="h-3 w-3" />
              Multimodal Analysis
            </div>
          </MagneticButton>
          <MagneticButton>
            <div className="flex items-center gap-2 rounded-full border border-white/10 bg-white/5 px-4 py-2 text-xs text-silver backdrop-blur-sm transition-colors hover:border-cyan/30 hover:text-cyan">
              <Sparkles className="h-3 w-3" />
              Deep Think Reasoning
            </div>
          </MagneticButton>
          <MagneticButton>
            <div className="flex items-center gap-2 rounded-full border border-white/10 bg-white/5 px-4 py-2 text-xs text-silver backdrop-blur-sm transition-colors hover:border-cyan/30 hover:text-cyan">
              <Zap className="h-3 w-3" />
              Real-time Simulation
            </div>
          </MagneticButton>
        </motion.div>

        {/* Action Card */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.6 }}
        >
          <SpotlightCard className="mx-auto max-w-md p-1">
            <div className="flex flex-col items-center justify-center space-y-6 rounded-lg bg-void/80 p-8 text-center backdrop-blur-sm">
              <motion.div
                className="relative rounded-full bg-gradient-to-br from-cyan/20 to-cyan/5 p-5 text-cyan"
                animate={{ rotate: [0, 5, -5, 0] }}
                transition={{ duration: 4, repeat: Infinity, ease: "easeInOut" }}
              >
                <div className="absolute inset-0 animate-ping rounded-full bg-cyan/20" />
                <Upload className="relative h-8 w-8" />
              </motion.div>

              <div className="space-y-2">
                <h3 className="font-serif text-2xl tracking-wide text-white">Initialize Analysis</h3>
                <p className="text-sm text-silver/60">Upload video to begin reasoning cycle.</p>
              </div>

              <MagneticButton strength={0.2} className="w-full">
                <Link
                  href="/upload"
                  className="group relative flex h-12 w-full items-center justify-center overflow-hidden rounded-lg bg-gradient-to-r from-cyan to-cyan/80 px-8 font-medium text-void transition-all hover:shadow-[0_0_30px_rgba(102,252,241,0.4)]"
                >
                  <span className="mr-2">Enter Laboratory</span>
                  <ArrowRight className="h-4 w-4 transition-transform group-hover:translate-x-1" />

                  {/* Shine effect */}
                  <motion.div
                    className="absolute inset-0 bg-gradient-to-r from-transparent via-white/20 to-transparent"
                    initial={{ x: "-100%" }}
                    animate={{ x: "100%" }}
                    transition={{ duration: 1.5, repeat: Infinity, repeatDelay: 3 }}
                  />
                </Link>
              </MagneticButton>
            </div>
          </SpotlightCard>
        </motion.div>

        {/* Footer */}
        <motion.div
          className="absolute bottom-8 text-xs uppercase tracking-widest text-white/20"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1 }}
        >
          Powered by Gemini 3 Pro • Q.E.D. v2.0
        </motion.div>
      </div>
    </main>
  );
}
