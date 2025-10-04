import React, { useState } from 'react';
import SearchPanel from './components/SearchPanel';
import SearchResults from './components/SearchResults';

const API_BASE_URL = 'http://localhost:8000/api';

const SearchPage = () => {
  const [results, setResults] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleSearch = async (query, category) => {
    setIsLoading(true);
    setError(null);
    setResults(null);

    try {
      const response = await fetch(`${API_BASE_URL}/search?query=${encodeURIComponent(query)}&category=${encodeURIComponent(category)}`);
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      const data = await response.json();
      setResults(data);
    } catch (e) {
      setError(e.message);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div>
      <h1>Meta-Search</h1>
      <SearchPanel onSearch={handleSearch} />
      {error && <div style={{ color: 'red' }}>Error: {error}</div>}
      <SearchResults results={results} isLoading={isLoading} />
    </div>
  );
};

export default SearchPage;