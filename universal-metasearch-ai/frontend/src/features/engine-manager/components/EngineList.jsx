import React from 'react';

const EngineList = ({ category, engines }) => {
  return (
    <div style={{ marginBottom: '20px', border: '1px solid #ccc', padding: '10px' }}>
      <h2>{category.charAt(0).toUpperCase() + category.slice(1)} Engines</h2>
      {engines.length > 0 ? (
        <ul>
          {engines.map(engine => (
            <li key={engine.name} style={{ marginBottom: '10px' }}>
              <strong>{engine.name}</strong>
              <p>URL Template: <code>{engine.url_template}</code></p>
              <p>Status: {engine.enabled ? 'Enabled' : 'Disabled'}</p>
              <button>Edit</button>
              <button>Delete</button>
            </li>
          ))}
        </ul>
      ) : (
        <p>No engines found in this category.</p>
      )}
    </div>
  );
};

export default EngineList;