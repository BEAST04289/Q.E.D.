"use client"

import { useState, useCallback } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Upload, FileVideo, X, File, Loader2 } from "lucide-react";
import { GlassCard } from "./GlassCard";
import { cn } from "@/lib/utils";

interface VideoUploaderProps {
    onFileSelect: (file: File) => void;
    className?: string;
}

export const VideoUploader = ({ onFileSelect, className }: VideoUploaderProps) => {
    const [isDragActive, setIsDragActive] = useState(false);
    const [selectedFile, setSelectedFile] = useState<File | null>(null);

    const handleDrag = useCallback((e: React.DragEvent) => {
        e.preventDefault();
        e.stopPropagation();
        if (e.type === "dragenter" || e.type === "dragover") {
            setIsDragActive(true);
        } else if (e.type === "dragleave") {
            setIsDragActive(false);
        }
    }, []);

    const handleDrop = useCallback((e: React.DragEvent) => {
        e.preventDefault();
        e.stopPropagation();
        setIsDragActive(false);

        if (e.dataTransfer.files && e.dataTransfer.files[0]) {
            const file = e.dataTransfer.files[0];
            if (file.type.startsWith("video/")) {
                setSelectedFile(file);
                onFileSelect(file);
            }
        }
    }, [onFileSelect]);

    const handleChange = useCallback((e: React.ChangeEvent<HTMLInputElement>) => {
        e.preventDefault();
        if (e.target.files && e.target.files[0]) {
            const file = e.target.files[0];
            setSelectedFile(file);
            onFileSelect(file);
        }
    }, [onFileSelect]);

    const removeFile = (e: React.MouseEvent) => {
        e.stopPropagation();
        setSelectedFile(null);
    };

    return (
        <div className={cn("w-full max-w-xl", className)}>
            <GlassCard className={cn(
                "relative flex h-64 w-full cursor-pointer flex-col items-center justify-center border-2 border-dashed transition-colors",
                isDragActive ? "border-cyan bg-cyan/5" : "border-white/10 hover:border-cyan/50 hover:bg-white/5",
                selectedFile ? "border-solid border-cyan/50" : ""
            )}>
                <input
                    type="file"
                    className="absolute inset-0 z-50 h-full w-full opacity-0"
                    accept="video/*"
                    onChange={handleChange}
                    onDragEnter={handleDrag}
                    onDragLeave={handleDrag}
                    onDragOver={handleDrag}
                    onDrop={handleDrop}
                    disabled={!!selectedFile}
                />

                <AnimatePresence mode="wait">
                    {!selectedFile ? (
                        <motion.div
                            key="upload-prompt"
                            initial={{ opacity: 0, y: 10 }}
                            animate={{ opacity: 1, y: 0 }}
                            exit={{ opacity: 0, y: -10 }}
                            className="flex flex-col items-center justify-center space-y-4 text-center"
                        >
                            <div className="relative">
                                <div className="absolute -inset-4 animate-pulse rounded-full bg-cyan/20 blur-xl" />
                                <div className="relative rounded-full bg-void p-4 ring-1 ring-white/10">
                                    <Upload className="h-8 w-8 text-cyan" />
                                </div>
                            </div>
                            <div className="space-y-1">
                                <p className="font-serif text-lg font-medium text-white">
                                    Drop measurement video here
                                </p>
                                <p className="text-sm text-silver/60">
                                    or click to browse filesystem
                                </p>
                            </div>
                            <div className="flex gap-2">
                                <span className="rounded bg-white/5 px-2 py-1 text-[10px] text-silver border border-white/5">MP4</span>
                                <span className="rounded bg-white/5 px-2 py-1 text-[10px] text-silver border border-white/5">MOV</span>
                                <span className="rounded bg-white/5 px-2 py-1 text-[10px] text-silver border border-white/5">WEBM</span>
                            </div>
                        </motion.div>
                    ) : (
                        <motion.div
                            key="file-selected"
                            initial={{ opacity: 0, scale: 0.95 }}
                            animate={{ opacity: 1, scale: 1 }}
                            exit={{ opacity: 0, scale: 0.95 }}
                            className="relative z-50 flex w-full max-w-sm items-center gap-4 rounded-lg bg-void/80 p-4 ring-1 ring-cyan/30 backdrop-blur-md"
                        >
                            <div className="rounded-md bg-cyan/10 p-2">
                                <FileVideo className="h-6 w-6 text-cyan" />
                            </div>
                            <div className="flex-1 overflow-hidden">
                                <p className="truncate text-sm font-medium text-white">
                                    {selectedFile.name}
                                </p>
                                <p className="text-xs text-silver/60">
                                    {(selectedFile.size / (1024 * 1024)).toFixed(2)} MB • Ready for analysis
                                </p>
                            </div>
                            <button
                                onClick={removeFile}
                                className="rounded-full p-1 hover:bg-white/10 text-silver hover:text-white transition-colors"
                            >
                                <X className="h-4 w-4" />
                            </button>
                        </motion.div>
                    )}
                </AnimatePresence>
            </GlassCard>
        </div>
    );
};
