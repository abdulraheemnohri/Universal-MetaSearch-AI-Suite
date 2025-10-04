import React, { useState } from 'react';

const SearchPanel = ({ onSearch }) => {
  const [query, setQuery] = useState('');
  const [category, setCategory] = useState('web');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (query.trim()) {
      onSearch(query, category);
    }
  };

  return (
    <form onSubmit={handleSubmit} style={{ marginBottom: '20px' }}>
      <input
        type="text"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Enter your search query..."
        style={{ width: '300px', marginRight: '10px' }}
      />
      <select value={category} onChange={(e) => setCategory(e.target.value)} style={{ marginRight: '10px' }}>
        <option value="web">Web</option>
        <option value="social">Social</option>
        <option value="phone">Phone</option>
      </select>
      <button type="submit">Search</button>
    </form>
  );
};

export default SearchPanel;