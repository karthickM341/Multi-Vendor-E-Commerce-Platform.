const Card = ({
  children,
  title,
  subtitle,
  action,
  className = "",
}) => {
  return (
    <div
      className={`
        rounded-2xl
        border border-slate-200
        bg-white
        shadow-sm
        transition-all
        duration-300
        hover:-translate-y-1
        hover:shadow-xl
        ${className}
      `}
    >
      {(title || subtitle || action) && (
        <div className="flex items-start justify-between border-b border-slate-100 px-6 py-5">

          <div>
            {title && (
              <h3 className="text-lg font-bold text-slate-800">
                {title}
              </h3>
            )}

            {subtitle && (
              <p className="mt-1 text-sm text-slate-500">
                {subtitle}
              </p>
            )}
          </div>

          {action && (
            <div>
              {action}
            </div>
          )}

        </div>
      )}

      <div className="p-6">
        {children}
      </div>

    </div>
  );
};

export default Card;