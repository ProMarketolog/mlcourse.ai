import React from 'react';

export const CTA = () => {
  return (
    <section className="py-20 bg-primary-500 text-white">
      <div className="container mx-auto px-4 text-center">
        <h2 className="text-4xl font-bold mb-6">
          Ready to Get Started?
        </h2>
        <p className="text-xl mb-8 opacity-90 max-w-2xl mx-auto">
          Join thousands of developers using Anomaly System for parallel artifact processing
        </p>
        <button className="px-10 py-4 bg-white text-primary-500 rounded-lg font-bold text-lg hover:bg-neutral-50 transition shadow-lg">
          Start Free Trial
        </button>
      </div>
    </section>
  );
};
