import React from 'react';
import { Link } from 'react-router-dom';

const Footer: React.FC = () => {
    return (
        <footer className="bg-dark-900 border-t border-dark-700 mt-auto">
            <div className="container-custom py-12">
                <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
                    {/* About */}
                    <div className="col-span-1 md:col-span-2">
                        <h3 className="text-xl font-bold text-white mb-4">Library Management System</h3>
                        <p className="text-slate-400 mb-4">
                            A modern library management system for browsing, reserving, and managing books.
                            Built with React, TypeScript, and FastAPI.
                        </p>
                    </div>

                    {/* Quick Links */}
                    <div>
                        <h4 className="text-lg font-semibold text-white mb-4">Quick Links</h4>
                        <ul className="space-y-2">
                            <li>
                                <Link to="/" className="text-slate-400 hover:text-primary-400 transition-colors">
                                    Home
                                </Link>
                            </li>
                            <li>
                                <Link to="/catalog" className="text-slate-400 hover:text-primary-400 transition-colors">
                                    Catalog
                                </Link>
                            </li>
                            <li>
                                <Link to="/dashboard" className="text-slate-400 hover:text-primary-400 transition-colors">
                                    Dashboard
                                </Link>
                            </li>
                        </ul>
                    </div>

                    {/* Contact */}
                    <div>
                        <h4 className="text-lg font-semibold text-white mb-4">Contact</h4>
                        <ul className="space-y-2 text-slate-400">
                            <li>Email: info@library.com</li>
                            <li>Phone: +1 234 567 890</li>
                            <li>Address: 123 Library St.</li>
                        </ul>
                    </div>
                </div>

                {/* Copyright */}
                <div className="mt-8 pt-8 border-t border-dark-700 text-center text-slate-500">
                    <p>&copy; {new Date().getFullYear()} Library Management System. All rights reserved.</p>
                </div>
            </div>
        </footer>
    );
};

export default Footer;
