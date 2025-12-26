const ViolationCard = ({ transaction, onClose, onShowCitation }) => {
  // Mock data - in real app, this would come from API
  const riskScore = 8; // Mock risk score
  const summary = "This transaction exceeds the threshold for cash deposits as per RBI guidelines, potentially indicating money laundering activities.";
  const policyTrigger = "Section 4.1: Cash deposits exceeding INR 50,000 require additional verification and may trigger suspicious activity reporting.";

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div className="bg-slate-800 p-6 rounded-lg max-w-lg w-full mx-4">
        <div className="flex items-center mb-4">
          <div className="w-8 h-8 bg-red-500 rounded-full flex items-center justify-center mr-3">
            <span className="text-white font-bold text-sm">!</span>
          </div>
          <h2 className="text-xl font-bold">Violation Alert</h2>
        </div>

        <div className="mb-4">
          <div className="text-sm text-slate-400 mb-2">Risk Score</div>
          <div className="flex items-center">
            <div className="w-16 h-16 border-4 border-red-500 rounded-full flex items-center justify-center text-lg font-bold mr-4">
              {riskScore}/10
            </div>
            <div className="text-sm text-slate-300">
              High risk transaction detected
            </div>
          </div>
        </div>

        <div className="mb-4">
          <div className="text-sm text-slate-400 mb-2">AI Summary</div>
          <p className="text-slate-300 bg-slate-900 p-3 rounded">{summary}</p>
        </div>

        <div className="mb-6">
          <div className="text-sm text-slate-400 mb-2">Policy Trigger</div>
          <pre className="bg-slate-900 p-3 rounded text-sm text-slate-300 border-l-4 border-red-500">{policyTrigger}</pre>
        </div>

        <div className="flex justify-end space-x-2">
          <button
            onClick={onClose}
            className="px-4 py-2 bg-slate-600 hover:bg-slate-500 rounded transition-colors"
          >
            Close
          </button>
          <button
            onClick={onShowCitation}
            className="px-4 py-2 bg-blue-600 hover:bg-blue-500 rounded transition-colors"
          >
            View Citation
          </button>
        </div>
      </div>
    </div>
  );
};

export default ViolationCard;