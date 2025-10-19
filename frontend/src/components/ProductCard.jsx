import React from "react";

export default function ProductCard({ item }) {
  return (
    <div className="bg-white shadow-lg rounded-2xl p-4 hover:scale-[1.02] transition-all">
      <img
        src={(item.images || "").split(",")[0]}
        alt={item.title}
        className="h-48 w-full object-cover rounded-lg mb-3"
        onError={(e) => (e.target.style.display = "none")}
      />
      <h2 className="text-lg font-semibold text-gray-900">{item.title}</h2>
      <p className="text-sm text-gray-600 mt-1">{item.brand}</p>
      <p className="text-sm mt-2">{item.ai_description || "No AI description available."}</p>

      <div className="flex justify-between items-center mt-3">
        <span className="text-indigo-600 font-bold">
          ₹{(item.price || 0).toFixed(2)}
        </span>
        <span className="text-xs text-gray-500">
          Score: {item.similarity_score?.toFixed(2)}
        </span>
      </div>
    </div>
  );
}
