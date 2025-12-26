import { useState, useEffect } from 'react';
import ViolationCard from './ViolationCard';
import CitationView from './CitationView';

const LiveMonitor = () => {
  const [transactions, setTransactions] = useState([]);
  const [selectedViolation, setSelectedViolation] = useState(null);
  const [showCitation, setShowCitation] = useState(false);

  useEffect(() => {
    const interval = setInterval(() => {
      const verdicts = ['Compliant', 'Violation', 'Pending'];
      const newTransaction = {
        id: Math.random().toString(36).substr(2, 9),
        amount: Math.floor(Math.random() * 100000) + 1000,
        user: `User${Math.floor(Math.random() * 1000)}`,
        verdict: verdicts[Math.floor(Math.random() * verdicts.length)],
      };
      setTransactions(prev => [newTransaction, ...prev].slice(0, 20)); // keep last 20
    }, 5000);

    return () => clearInterval(interval);
  }, []);

  const getBadgeClass = (verdict) => {
    switch (verdict) {
      case 'Compliant': return 'bg-green-500 text-white';
      case 'Violation': return 'bg-red-500 text-white cursor-pointer hover:bg-red-600';
      case 'Pending': return 'bg-yellow-500 text-black';
      default: return 'bg-gray-500 text-white';
    }
  };

  const handleViolationClick = (tx) => {
    if (tx.verdict === 'Violation') {
      setSelectedViolation(tx);
    }
  };

  return (
    <div>
      <h1 className="text-2xl font-bold mb-4">Live Transaction Monitor</h1>
      <div className="bg-slate-800 rounded-lg p-4 max-h-96 overflow-y-auto">
        {transactions.length === 0 ? (
          <p className="text-slate-400">Waiting for transactions...</p>
        ) : (
          transactions.map((tx, index) => (
            <div key={tx.id} className="flex justify-between items-center py-2 border-b border-slate-700 last:border-b-0">
              <div>
                <span className="font-mono text-sm text-slate-300">{tx.id}</span>
                <span className="ml-4 text-slate-100">${tx.amount.toLocaleString()}</span>
                <span className="ml-4 text-slate-300">{tx.user}</span>
              </div>
              <span
                className={`px-2 py-1 rounded text-xs font-semibold ${getBadgeClass(tx.verdict)}`}
                onClick={() => handleViolationClick(tx)}
              >
                {tx.verdict}
              </span>
            </div>
          ))
        )}
      </div>

      {selectedViolation && !showCitation && (
        <ViolationCard
          transaction={selectedViolation}
          onClose={() => setSelectedViolation(null)}
          onShowCitation={() => setShowCitation(true)}
        />
      )}

      {showCitation && (
        <CitationView onClose={() => { setShowCitation(false); setSelectedViolation(null); }} />
      )}
    </div>
  );
};

export default LiveMonitor;