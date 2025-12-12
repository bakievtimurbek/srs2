import React, { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import { useNavigate } from 'react-router-dom';
import Card from '../components/ui/Card';
import Button from '../components/ui/Button';
import Spinner from '../components/ui/Spinner';
import { authService } from '../services/auth.service';
import { reservationService } from '../services/reservation.service';
import { Reservation } from '../types/library.types';
import { User } from '../types/user.types';

const Dashboard: React.FC = () => {
    const navigate = useNavigate();
    const [user, setUser] = useState<User | null>(null);
    const [reservations, setReservations] = useState<Reservation[]>([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        if (!authService.isAuthenticated()) {
            navigate('/login');
            return;
        }
        loadDashboardData();
    }, []);

    const loadDashboardData = async () => {
        try {
            const currentUser = await authService.getCurrentUser();
            setUser(currentUser);
            const userReservations = await reservationService.getReservations();
            setReservations(userReservations);
        } catch (error) {
            console.error('Error loading dashboard:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleCancelReservation = async (id: number) => {
        try {
            await reservationService.cancelReservation(id);
            setReservations(reservations.filter((r) => r.id_reservation !== id));
        } catch (error) {
            console.error('Error canceling reservation:', error);
        }
    };

    if (loading) {
        return (
            <div className="min-h-screen bg-dark-900 flex items-center justify-center">
                <Spinner size="lg" />
            </div>
        );
    }

    return (
        <div className="min-h-screen bg-dark-900 py-12">
            <div className="container-custom">
                {/* Header */}
                <motion.div
                    initial={{ opacity: 0, y: -20 }}
                    animate={{ opacity: 1, y: 0 }}
                    className="mb-12"
                >
                    <h1 className="text-5xl font-display font-bold text-white mb-2">
                        Welcome, {user?.name}!
                    </h1>
                    <p className="text-xl text-slate-400">Manage your library activity</p>
                </motion.div>

                {/* Stats Cards */}
                <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12">
                    <Card className="p-6">
                        <div className="flex items-center gap-4">
                            <div className="w-12 h-12 bg-primary-500/20 rounded-lg flex items-center justify-center">
                                <svg
                                    className="w-6 h-6 text-primary-400"
                                    fill="none"
                                    stroke="currentColor"
                                    viewBox="0 0 24 24"
                                >
                                    <path
                                        strokeLinecap="round"
                                        strokeLinejoin="round"
                                        strokeWidth={2}
                                        d="M5 5a2 2 0 012-2h10a2 2 0 012 2v16l-7-3.5L5 21V5z"
                                    />
                                </svg>
                            </div>
                            <div>
                                <p className="text-slate-400 text-sm">Active Reservations</p>
                                <p className="text-3xl font-bold text-white">{reservations.length}</p>
                            </div>
                        </div>
                    </Card>

                    <Card className="p-6">
                        <div className="flex items-center gap-4">
                            <div className="w-12 h-12 bg-green-500/20 rounded-lg flex items-center justify-center">
                                <svg
                                    className="w-6 h-6 text-green-400"
                                    fill="none"
                                    stroke="currentColor"
                                    viewBox="0 0 24 24"
                                >
                                    <path
                                        strokeLinecap="round"
                                        strokeLinejoin="round"
                                        strokeWidth={2}
                                        d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"
                                    />
                                </svg>
                            </div>
                            <div>
                                <p className="text-slate-400 text-sm">Books Borrowed</p>
                                <p className="text-3xl font-bold text-white">0</p>
                            </div>
                        </div>
                    </Card>

                    <Card className="p-6">
                        <div className="flex items-center gap-4">
                            <div className="w-12 h-12 bg-red-500/20 rounded-lg flex items-center justify-center">
                                <svg
                                    className="w-6 h-6 text-red-400"
                                    fill="none"
                                    stroke="currentColor"
                                    viewBox="0 0 24 24"
                                >
                                    <path
                                        strokeLinecap="round"
                                        strokeLinejoin="round"
                                        strokeWidth={2}
                                        d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
                                    />
                                </svg>
                            </div>
                            <div>
                                <p className="text-slate-400 text-sm">Outstanding Fines</p>
                                <p className="text-3xl font-bold text-white">$0</p>
                            </div>
                        </div>
                    </Card>
                </div>

                {/* Reservations Table */}
                <Card className="p-6">
                    <div className="flex items-center justify-between mb-6">
                        <h2 className="text-2xl font-bold text-white">My Reservations</h2>
                        <Button onClick={() => navigate('/catalog')}>Browse Books</Button>
                    </div>

                    {reservations.length === 0 ? (
                        <div className="text-center py-12">
                            <div className="text-6xl mb-4">📚</div>
                            <h3 className="text-xl font-semibold text-white mb-2">
                                No active reservations
                            </h3>
                            <p className="text-slate-400 mb-6">
                                Start exploring our catalog and reserve your favorite books
                            </p>
                            <Button onClick={() => navigate('/catalog')}>Browse Catalog</Button>
                        </div>
                    ) : (
                        <div className="overflow-x-auto">
                            <table className="w-full">
                                <thead>
                                    <tr className="border-b border-dark-700">
                                        <th className="text-left py-3 px-4 text-slate-400 font-medium">
                                            Copy ID
                                        </th>
                                        <th className="text-left py-3 px-4 text-slate-400 font-medium">
                                            Reserved Date
                                        </th>
                                        <th className="text-left py-3 px-4 text-slate-400 font-medium">
                                            Expires
                                        </th>
                                        <th className="text-right py-3 px-4 text-slate-400 font-medium">
                                            Actions
                                        </th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {reservations.map((reservation) => (
                                        <tr
                                            key={reservation.id_reservation}
                                            className="border-b border-dark-700 hover:bg-dark-700/50 transition-colors"
                                        >
                                            <td className="py-4 px-4 text-white">
                                                Copy #{reservation.id_copy}
                                            </td>
                                            <td className="py-4 px-4 text-slate-300">
                                                {new Date(reservation.reservation_date).toLocaleDateString()}
                                            </td>
                                            <td className="py-4 px-4 text-slate-300">
                                                {new Date(reservation.expiration_date).toLocaleDateString()}
                                            </td>
                                            <td className="py-4 px-4 text-right">
                                                <Button
                                                    variant="secondary"
                                                    onClick={() => handleCancelReservation(reservation.id_reservation)}
                                                >
                                                    Cancel
                                                </Button>
                                            </td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        </div>
                    )}
                </Card>
            </div>
        </div>
    );
};

export default Dashboard;
