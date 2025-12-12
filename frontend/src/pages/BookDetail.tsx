import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import Button from '../components/ui/Button';
import Spinner from '../components/ui/Spinner';
import Modal from '../components/ui/Modal';
import { bookService } from '../services/book.service';
import { reservationService } from '../services/reservation.service';
import { authService } from '../services/auth.service';
import { Book } from '../types/book.types';

const BookDetail: React.FC = () => {
    const { id } = useParams<{ id: string }>();
    const navigate = useNavigate();
    const [book, setBook] = useState<Book | null>(null);
    const [loading, setLoading] = useState(true);
    const [reserving, setReserving] = useState(false);
    const [showModal, setShowModal] = useState(false);
    const [modalMessage, setModalMessage] = useState('');
    const isAuthenticated = authService.isAuthenticated();

    useEffect(() => {
        loadBook();
    }, [id]);

    const loadBook = async () => {
        if (!id) return;
        try {
            const data = await bookService.getBook(parseInt(id));
            setBook(data);
        } catch (error) {
            console.error('Error loading book:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleReserve = async () => {
        if (!isAuthenticated) {
            navigate('/login');
            return;
        }

        if (!book) return;

        setReserving(true);
        try {
            // For simplicity, we'll reserve the first copy (in real app, would show available copies)
            await reservationService.createReservation(book.id_book);
            setModalMessage('Book reserved successfully!');
            setShowModal(true);
        } catch (error: any) {
            setModalMessage(error.response?.data?.detail || 'Failed to reserve book');
            setShowModal(true);
        } finally {
            setReserving(false);
        }
    };

    if (loading) {
        return (
            <div className="min-h-screen bg-dark-900 flex items-center justify-center">
                <Spinner size="lg" />
            </div>
        );
    }

    if (!book) {
        return (
            <div className="min-h-screen bg-dark-900 flex items-center justify-center">
                <div className="text-center">
                    <h2 className="text-3xl font-bold text-white mb-4">Book not found</h2>
                    <Button onClick={() => navigate('/catalog')}>Back to Catalog</Button>
                </div>
            </div>
        );
    }

    return (
        <div className="min-h-screen bg-dark-900 py-12">
            <div className="container-custom">
                <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    className="grid grid-cols-1 lg:grid-cols-2 gap-12"
                >
                    {/* Book Image */}
                    <div className="card overflow-hidden">
                        <img
                            src={book.image_url || 'https://via.placeholder.com/600x900?text=No+Cover'}
                            alt={book.title}
                            className="w-full h-auto object-cover"
                        />
                    </div>

                    {/* Book Details */}
                    <div>
                        <motion.h1
                            initial={{ opacity: 0, x: -20 }}
                            animate={{ opacity: 1, x: 0 }}
                            className="text-5xl font-display font-bold text-white mb-4"
                        >
                            {book.title}
                        </motion.h1>

                        <motion.p
                            initial={{ opacity: 0, x: -20 }}
                            animate={{ opacity: 1, x: 0 }}
                            transition={{ delay: 0.1 }}
                            className="text-2xl text-primary-400 mb-6"
                        >
                            by {book.author}
                        </motion.p>

                        <motion.div
                            initial={{ opacity: 0, x: -20 }}
                            animate={{ opacity: 1, x: 0 }}
                            transition={{ delay: 0.2 }}
                            className="flex flex-wrap gap-4 mb-8"
                        >
                            {book.year && (
                                <div className="card px-4 py-2">
                                    <span className="text-slate-400 text-sm">Year</span>
                                    <p className="text-white font-semibold">{book.year}</p>
                                </div>
                            )}
                            {book.genre && (
                                <div className="card px-4 py-2">
                                    <span className="text-slate-400 text-sm">Genre</span>
                                    <p className="text-white font-semibold">{book.genre}</p>
                                </div>
                            )}
                            {book.isbn && (
                                <div className="card px-4 py-2">
                                    <span className="text-slate-400 text-sm">ISBN</span>
                                    <p className="text-white font-semibold">{book.isbn}</p>
                                </div>
                            )}
                        </motion.div>

                        {book.description && (
                            <motion.div
                                initial={{ opacity: 0, x: -20 }}
                                animate={{ opacity: 1, x: 0 }}
                                transition={{ delay: 0.3 }}
                                className="mb-8"
                            >
                                <h2 className="text-2xl font-bold text-white mb-4">Description</h2>
                                <p className="text-slate-300 leading-relaxed">{book.description}</p>
                            </motion.div>
                        )}

                        <motion.div
                            initial={{ opacity: 0, x: -20 }}
                            animate={{ opacity: 1, x: 0 }}
                            transition={{ delay: 0.4 }}
                            className="flex gap-4"
                        >
                            <Button
                                variant="primary"
                                className="text-lg"
                                onClick={handleReserve}
                                loading={reserving}
                                disabled={book.is_offline}
                            >
                                {book.is_offline ? 'Temporarily Unavailable' : 'Reserve Book'}
                            </Button>
                            <Button
                                variant="secondary"
                                className="text-lg"
                                onClick={() => navigate('/catalog')}
                            >
                                Back to Catalog
                            </Button>
                        </motion.div>
                    </div>
                </motion.div>
            </div>

            {/* Success/Error Modal */}
            <Modal
                isOpen={showModal}
                onClose={() => setShowModal(false)}
                title="Reservation"
            >
                <p className="text-white text-center text-lg">{modalMessage}</p>
                <Button
                    variant="primary"
                    className="w-full mt-6"
                    onClick={() => {
                        setShowModal(false);
                        if (modalMessage.includes('success')) {
                            navigate('/dashboard');
                        }
                    }}
                >
                    OK
                </Button>
            </Modal>
        </div>
    );
};

export default BookDetail;
