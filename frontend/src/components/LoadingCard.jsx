import React from "react";

export default function LoadingCard() {
  return (
    <div className="animate-pulse bg-white dark:bg-gray-800 rounded-2xl p-4 shadow-md">
      <div className="h-48 w-full bg-gray-200 dark:bg-gray-700 rounded-lg mb-4"></div>
      <div className="h-4 bg-gray-200 dark:bg-gray-700 rounded w-3/4 mb-2"></div>
      <div className="h-3 bg-gray-200 dark:bg-gray-700 rounded w-1/2"></div>
      <div className="h-4 bg-gray-200 dark:bg-gray-700 rounded w-1/3 mt-4"></div>
    </div>
  );
}
