import React from 'react';
import { motion } from 'framer-motion';
import { Book } from '../types/book.types';
import { useNavigate } from 'react-router-dom';

interface BookCardProps {
    book: Book;
}

const BookCard: React.FC<BookCardProps> = ({ book }) => {
    const navigate = useNavigate();

    return (
        <motion.div
            whileHover={{ y: -8 }}
            transition={{ duration: 0.3 }}
            onClick={() => navigate(`/books/${book.id_book}`)}
            className="card card-hover cursor-pointer group"
        >
            {/* Book Image */}
            <div className="relative h-64 overflow-hidden bg-dark-700">
                <img
                    src={book.image_url || 'https://via.placeholder.com/400x600?text=No+Cover'}
                    alt={book.title}
                    className="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500"
                />
                {book.is_offline && (
                    <div className="absolute top-3 right-3 bg-red-500 text-white px-3 py-1 rounded-full text-xs font-semibold">
                        Offline
                    </div>
                )}
            </div>

            {/* Book Details */}
            <div className="p-5">
                <h3 className="text-lg font-bold text-white mb-1 line-clamp-2 group-hover:text-primary-400 transition-colors">
                    {book.title}
                </h3>
                <p className="text-slate-400 text-sm mb-2">{book.author}</p>

                <div className="flex items-center gap-3 text-xs text-slate-500">
                    {book.year && <span>{book.year}</span>}
                    {book.genre && (
                        <>
                            <span>•</span>
                            <span className="px-2 py-1 bg-primary-900/30 text-primary-400 rounded">
                                {book.genre}
                            </span>
                        </>
                    )}
                </div>

                {book.description && (
                    <p className="mt-3 text-sm text-slate-400 line-clamp-2">
                        {book.description}
                    </p>
                )}
            </div>
        </motion.div>
    );
};

export default BookCard;
