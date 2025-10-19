// frontend/src/App.jsx
import { useState } from "react";
import axios from "axios";

function App() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSearch = async () => {
    if (!query.trim()) return;
    setLoading(true);
    setError("");

    try {
      const response = await axios.get(
        `http://127.0.0.1:8000/api/recommend?query=${encodeURIComponent(query)}`
      );
      let data = response.data.recommendations || [];

      //  Remove duplicates based on title
      const unique = [];
      const seen = new Set();
      for (const item of data) {
        const title = (item.title || "").trim().toLowerCase();
        if (!seen.has(title)) {
          seen.add(title);
          unique.push(item);
        }
      }

      setResults(unique);
    } catch (err) {
      console.error(err);
      setError("⚠️ Unable to fetch recommendations. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 text-gray-800 flex flex-col items-center py-10 px-4">
      {/* Header */}
      <h1 className="text-3xl sm:text-4xl font-bold mb-6 text-center flex items-center gap-2">
        🪑 AI PRODUCT RECOMMENDATION 
      </h1>

      {/* Search Bar */}
      <div className="w-full max-w-3xl flex flex-col sm:flex-row gap-3 mb-8">
        <input
          type="text"
          placeholder="Search for 'wooden chair' or 'sofa set'"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSearch()}
          className="flex-1 px-4 py-3 border border-gray-300 rounded-xl shadow-sm focus:ring-2 focus:ring-purple-400 outline-none"
        />
        <button
          onClick={handleSearch}
          className="bg-purple-600 hover:bg-purple-700 text-white px-6 py-3 rounded-xl shadow-md transition-all"
        >
          {loading ? "Searching..." : "Search"}
        </button>
      </div>

      {/* Error Message */}
      {error && <p className="text-red-600 mb-4">{error}</p>}

      {/* Results Grid */}
      <div className="w-full max-w-7xl grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
        {results.length > 0 &&
          results.map((item, idx) => (
            <div
              key={idx}
              className="bg-white shadow-lg rounded-2xl p-4 hover:shadow-xl transition-all border border-gray-100 flex flex-col"
            >
              {/* Product Image */}
              <img
                src={
                  Array.isArray(item.images)
                    ? item.images[0]
                    : item.images || "https://via.placeholder.com/400x300?text=No+Image"
                }
                alt={item.title || "Furniture item"}
                className="w-full h-48 object-cover rounded-lg mb-3 bg-gray-100"
                onError={(e) =>
                  (e.target.src = "https://via.placeholder.com/400x300?text=No+Image")
                }
              />

              {/* Product Info */}
              <h2 className="text-lg font-semibold text-gray-900 mb-1">
                {item.title || "Untitled Product"}
              </h2>
              <p className="text-sm text-purple-600 mb-1">
                {item.brand || "Unknown Brand"}
              </p>

              {/* AI Description */}
              <p className="text-sm text-gray-700 mb-2">
                {item.ai_description && item.ai_description !== "AI description unavailable."
                  ? item.ai_description
                  : "✨ Description will appear here once AI generates it."}
              </p>

              <p className="text-xs text-gray-500 mt-auto">
                Category: {item.category || "Furniture"}
              </p>
            </div>
          ))}
      </div>

      {/* Footer */}
      <footer className="mt-10 text-center text-sm text-gray-500">
        Built with ❤️ using FastAPI + React + TailwindCSS + FAISS
      </footer>
    </div>
  );
}

export default App;
