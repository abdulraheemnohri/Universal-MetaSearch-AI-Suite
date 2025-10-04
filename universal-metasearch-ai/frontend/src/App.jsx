import React from 'react';
import EngineManager from './features/engine-manager/EngineManager';
import SearchPage from './features/search/SearchPage';
import './App.css';

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <h1>Universal OSINT MetaSearch AI Suite</h1>
      </header>
      <main>
        <SearchPage />
        <hr style={{ margin: '40px 0' }} />
        <EngineManager />
      </main>
    </div>
  );
}

export default App;