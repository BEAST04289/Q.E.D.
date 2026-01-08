"use client";

import { useState, useCallback } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Upload, FileVideo, Video } from "lucide-react";
import { cn } from "@/lib/utils";

interface UploadZoneProps {
    onFileSelect: (file: File) => void;
}

export function UploadZone({ onFileSelect }: UploadZoneProps) {
    const [isDragging, setIsDragging] = useState(false);

    const handleDrag = useCallback((e: React.DragEvent) => {
        e.preventDefault();
        e.stopPropagation();
        if (e.type === "dragenter" || e.type === "dragover") {
            setIsDragging(true);
        } else if (e.type === "dragleave") {
            setIsDragging(false);
        }
    }, []);

    const handleDrop = useCallback(
        (e: React.DragEvent) => {
            e.preventDefault();
            e.stopPropagation();
            setIsDragging(false);

            if (e.dataTransfer.files && e.dataTransfer.files[0]) {
                const file = e.dataTransfer.files[0];
                if (file.type.startsWith("video/")) {
                    onFileSelect(file);
                }
            }
        },
        [onFileSelect]
    );

    const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        if (e.target.files && e.target.files[0]) {
            onFileSelect(e.target.files[0]);
        }
    };

    return (
        <div className="w-full max-w-2xl mx-auto my-12">
            <motion.div
                layout
                className={cn(
                    "relative group cursor-pointer overflow-hidden rounded-3xl border-2 border-dashed transition-colors duration-200",
                    isDragging
                        ? "border-primary bg-primary/5"
                        : "border-muted-foreground/25 hover:border-primary/50 hover:bg-muted/50"
                )}
                onDragEnter={handleDrag}
                onDragLeave={handleDrag}
                onDragOver={handleDrag}
                onDrop={handleDrop}
                onClick={() => document.getElementById("file-upload")?.click()}
            >
                <input
                    id="file-upload"
                    type="file"
                    className="hidden"
                    accept="video/*"
                    onChange={handleChange}
                />

                <div className="flex flex-col items-center justify-center py-20 px-4 text-center space-y-4">
                    <div className="relative">
                        <motion.div
                            initial={{ scale: 1 }}
                            animate={{ scale: isDragging ? 1.1 : 1 }}
                            className={cn(
                                "p-4 rounded-full bg-secondary transition-colors",
                                isDragging ? "bg-primary/20 text-primary" : "text-muted-foreground"
                            )}
                        >
                            <Upload className="w-10 h-10" />
                        </motion.div>

                        {/* Glow Effect */}
                        <div className={cn(
                            "absolute inset-0 rounded-full blur-xl opacity-0 transition-opacity duration-500",
                            isDragging ? "bg-primary/40 opacity-100" : "group-hover:opacity-20 bg-primary/20"
                        )} />
                    </div>

                    <div className="space-y-1">
                        <h3 className="text-xl font-medium tracking-tight text-foreground">
                            {isDragging ? "Drop to Analyze" : "Upload Experiment Video"}
                        </h3>
                        <p className="text-sm text-muted-foreground max-w-xs mx-auto">
                            Drag and drop your physics phenomenon here, or click to browse.
                        </p>
                        <div className="pt-2 flex items-center justify-center gap-2 text-xs text-muted-foreground/60 uppercase tracking-widest">
                            <FileVideo className="w-3 h-3" />
                            <span>MP4, MOV, WEBM</span>
                        </div>
                    </div>
                </div>
            </motion.div>
        </div>
    );
}
