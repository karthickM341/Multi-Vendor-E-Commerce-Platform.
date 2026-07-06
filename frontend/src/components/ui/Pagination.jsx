const Pagination = ({
  currentPage,
  totalPages,
  onPageChange,
}) => {
  return (
    <div className="mt-6 flex items-center justify-between">
      <button
        onClick={() => onPageChange(currentPage - 1)}
        disabled={currentPage === 1}
        className="rounded-lg border px-4 py-2 text-sm font-medium
                   disabled:cursor-not-allowed disabled:opacity-50
                   hover:bg-gray-100"
      >
        Previous
      </button>

      <span className="text-sm font-medium text-gray-600">
        Page {currentPage} of {totalPages}
      </span>

      <button
        onClick={() => onPageChange(currentPage + 1)}
        disabled={currentPage === totalPages}
        className="rounded-lg border px-4 py-2 text-sm font-medium
                   disabled:cursor-not-allowed disabled:opacity-50
                   hover:bg-gray-100"
      >
        Next
      </button>
    </div>
  );
};

export default Pagination;