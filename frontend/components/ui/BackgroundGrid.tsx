import React from 'react';

export const BackgroundGrid = () => (
    <div className="fixed inset-0 -z-50 h-full w-full bg-void">
        <div className="absolute inset-0 bg-[linear-gradient(to_right,#1f2833_1px,transparent_1px),linear-gradient(to_bottom,#1f2833_1px,transparent_1px)] bg-[size:4rem_4rem] opacity-20" />
        <div className="absolute bottom-0 left-0 right-0 top-0 bg-[radial-gradient(circle_800px_at_50%_200px,#1f2833,transparent)] opacity-40" />
    </div>
);
