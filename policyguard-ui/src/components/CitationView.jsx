const CitationView = ({ onClose }) => {
  const aiAnalysis = "The transaction involves a cash deposit of INR 75,000, which violates the RBI's Know Your Customer (KYC) norms under Section 4.1. The user has not provided sufficient documentation for amounts exceeding INR 50,000. This could indicate potential money laundering or suspicious activity that requires immediate reporting to the Financial Intelligence Unit (FIU).";

  const pdfText = `Master Direction - Know Your Customer (KYC) Direction, 2016

Section 4.1: Every banking company shall, while undertaking customer due diligence, ensure that:

(a) The identity of the customer is established to the satisfaction of the banking company;

(b) The address of the customer is verified;

(c) The customer is classified as low, medium or high risk depending on the perceived risk of money laundering or terrorist financing;

(d) Cash deposits exceeding INR 50,000 require additional verification and may trigger suspicious activity reporting.

Section 4.2: Banking companies shall maintain records of all transactions, including the nature of the transaction, the amount involved, and the parties to the transaction.`;

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex z-50">
      <div className="flex-1 p-4">
        <div className="bg-slate-800 p-6 rounded-lg h-full overflow-y-auto">
          <h2 className="text-xl font-bold mb-4 text-blue-400">AI Analysis & Reasoning</h2>
          <p className="text-slate-300 leading-relaxed">{aiAnalysis}</p>
        </div>
      </div>
      <div className="flex-1 p-4">
        <div className="bg-slate-800 p-6 rounded-lg h-full overflow-y-auto">
          <h2 className="text-xl font-bold mb-4 text-blue-400">Regulatory Citation</h2>
          <pre className="text-slate-300 whitespace-pre-wrap text-sm leading-relaxed bg-slate-900 p-4 rounded border-l-4 border-blue-500">{pdfText}</pre>
        </div>
      </div>
      <button
        onClick={onClose}
        className="absolute top-4 right-4 px-4 py-2 bg-red-600 hover:bg-red-500 rounded transition-colors z-10"
      >
        Close
      </button>
    </div>
  );
};

export default CitationView;