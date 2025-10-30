import React from 'react';

export const Features = () => {
  const features = [
    {
      title: 'Parallel Processing',
      description: 'Execute multiple operations simultaneously with smart dependency resolution',
      icon: '⚡'
    },
    {
      title: 'State Management',
      description: 'Track artifact versions with git-like history and rollback capabilities',
      icon: '📊'
    },
    {
      title: 'Conflict Resolution',
      description: 'Automatic merge strategies for non-conflicting changes',
      icon: '🔄'
    },
    {
      title: 'Quality Assurance',
      description: 'Built-in validation and consistency checks across all artifacts',
      icon: '✓'
    }
  ];

  return (
    <section className="py-20 bg-neutral-50">
      <div className="container mx-auto px-4">
        <h2 className="text-4xl font-bold text-center mb-12">Key Features</h2>
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
          {features.map((feature, index) => (
            <div key={index} className="bg-white p-6 rounded-lg shadow-md hover:shadow-lg transition">
              <div className="text-4xl mb-4">{feature.icon}</div>
              <h3 className="text-xl font-semibold mb-2">{feature.title}</h3>
              <p className="text-neutral-600">{feature.description}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};
