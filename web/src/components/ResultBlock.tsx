type ResultBlockProps = {
  title: string;
  children: React.ReactNode;
};

export function ResultBlock({ title, children }: ResultBlockProps) {
  return (
    <div className="result-block" role="status">
      <h3>{title}</h3>
      {children}
    </div>
  );
}
