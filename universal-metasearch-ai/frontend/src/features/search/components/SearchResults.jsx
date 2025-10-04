import React from 'react';

const SearchResults = ({ results, isLoading }) => {
  if (isLoading) {
    return <div>Searching...</div>;
  }

  if (!results || results.length === 0) {
    return <div>No results found.</div>;
  }

  return (
    <div>
      <h2>Search Results</h2>
      {results.map((result, index) => (
        <div key={index} style={{ border: '1px solid #eee', padding: '10px', marginBottom: '10px' }}>
          <h3><a href={result.url} target="_blank" rel="noopener noreferrer">{result.title}</a></h3>
          <p>{result.snippet}</p>
          <small>{result.url}</small>
        </div>
      ))}
    </div>
  );
};

export default SearchResults;