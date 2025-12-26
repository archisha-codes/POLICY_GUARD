import { Monitor, BookOpen, FileText, Settings, Bell, Search } from 'lucide-react';

const Layout = ({ children }) => {
  return (
    <div className="flex h-screen bg-slate-900 text-slate-100">
      {/* Sidebar */}
      <div className="w-64 bg-slate-800 p-4 fixed h-full">
        <h2 className="text-xl font-bold mb-4">PolicyGuard</h2>
        <nav>
          <ul>
            <li className="mb-2">
              <a href="#" className="flex items-center hover:text-blue-400">
                <Monitor className="mr-2" size={20} /> Live Monitor
              </a>
            </li>
            <li className="mb-2">
              <a href="#" className="flex items-center hover:text-blue-400">
                <BookOpen className="mr-2" size={20} /> Policy Library
              </a>
            </li>
            <li className="mb-2">
              <a href="#" className="flex items-center hover:text-blue-400">
                <FileText className="mr-2" size={20} /> Violation Reports
              </a>
            </li>
            <li className="mb-2">
              <a href="#" className="flex items-center hover:text-blue-400">
                <Settings className="mr-2" size={20} /> Settings
              </a>
            </li>
          </ul>
        </nav>
      </div>
      {/* Main content */}
      <div className="flex-1 ml-64">
        {/* Top bar */}
        <div className="bg-slate-800 p-4 flex justify-between items-center border-b border-slate-700">
          <div className="text-sm">
            System Status: <span className="text-green-400 font-semibold">Online</span>
          </div>
          <div className="flex items-center">
            <div className="relative mr-4">
              <Search className="absolute left-2 top-2.5 h-4 w-4 text-slate-400" />
              <input
                type="text"
                placeholder="Search transactions..."
                className="bg-slate-700 text-slate-100 pl-8 pr-4 py-2 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <Bell className="cursor-pointer hover:text-blue-400" size={20} />
          </div>
        </div>
        {/* Content */}
        <div className="p-4">
          {children}
        </div>
      </div>
    </div>
  );
};

export default Layout;