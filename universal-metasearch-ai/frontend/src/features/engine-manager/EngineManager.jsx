import React from 'react';
import { useApi } from '../../hooks/useApi';
import EngineList from './components/EngineList';

const EngineManager = () => {
  const { data: engines, isLoading, error } = useApi('/engines');

  if (isLoading) {
    return <div>Loading engines...</div>;
  }

  if (error) {
    return <div>Error: {error}</div>;
  }

  return (
    <div>
      <h1>Search Engine Manager</h1>
      {engines && Object.keys(engines).map(category => (
        <EngineList key={category} category={category} engines={engines[category]} />
      ))}
    </div>
  );
};

export default EngineManager;