import React from 'react';

export const Hero = () => {
  return (
    <section className="relative bg-gradient-to-br from-primary-500 to-secondary-500 text-white py-24">
      <div className="container mx-auto px-4">
        <div className="max-w-4xl mx-auto text-center">
          <h1 className="text-5xl font-bold mb-6">
            Welcome to Anomaly System
          </h1>
          <p className="text-xl mb-8 opacity-90">
            Parallel artifact processing for modern development workflows
          </p>
          <div className="flex gap-4 justify-center">
            <button className="px-8 py-3 bg-white text-primary-500 rounded-lg font-semibold hover:bg-neutral-50 transition">
              Get Started
            </button>
            <button className="px-8 py-3 border-2 border-white text-white rounded-lg font-semibold hover:bg-white/10 transition">
              Learn More
            </button>
          </div>
        </div>
      </div>
    </section>
  );
};
