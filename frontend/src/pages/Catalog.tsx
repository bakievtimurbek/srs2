import React, { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import BookCard from '../components/BookCard';
import Input from '../components/ui/Input';
import Button from '../components/ui/Button';
import Spinner from '../components/ui/Spinner';
import { bookService } from '../services/book.service';
import { Book } from '../types/book.types';

const Catalog: React.FC = () => {
    const [books, setBooks] = useState<Book[]>([]);
    const [loading, setLoading] = useState(true);
    const [search, setSearch] = useState('');
    const [genreFilter, setGenreFilter] = useState('');
    const [yearFilter, setYearFilter] = useState('');

    const genres = ['Fiction', 'Fantasy', 'Science Fiction', 'Romance', 'Classic', 'Dystopian', 'Adventure', 'Historical Fiction', 'Political Satire', 'Epic'];

    useEffect(() => {
        loadBooks();
    }, [search, genreFilter, yearFilter]);

    const loadBooks = async () => {
        setLoading(true);
        try {
            const params: any = {};
            if (search) params.search = search;
            if (genreFilter) params.genre = genreFilter;
            if (yearFilter) params.year = parseInt(yearFilter);

            const data = await bookService.getBooks(params);
            setBooks(data);
        } catch (error) {
            console.error('Error loading books:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleReset = () => {
        setSearch('');
        setGenreFilter('');
        setYearFilter('');
    };

    return (
        <div className="min-h-screen bg-dark-900 py-12">
            <div className="container-custom">
                {/* Header */}
                <motion.div
                    initial={{ opacity: 0, y: -20 }}
                    animate={{ opacity: 1, y: 0 }}
                    className="text-center mb-12"
                >
                    <h1 className="text-5xl md:text-6xl font-display font-bold text-white mb-4">
                        Book Catalog
                    </h1>
                    <p className="text-xl text-slate-400">
                        Explore our complete collection
                    </p>
                </motion.div>

                <div className="grid grid-cols-1 lg:grid-cols-4 gap-8">
                    {/* Filters Sidebar */}
                    <motion.aside
                        initial={{ opacity: 0, x: -20 }}
                        animate={{ opacity: 1, x: 0 }}
                        className="lg:col-span-1"
                    >
                        <div className="card p-6 sticky top-24">
                            <h2 className="text-2xl font-bold text-white mb-6">Filters</h2>

                            {/* Search */}
                            <div className="mb-6">
                                <Input
                                    label="Search"
                                    type="text"
                                    placeholder="Title or author..."
                                    value={search}
                                    onChange={(e) => setSearch(e.target.value)}
                                />
                            </div>

                            {/* Genre Filter */}
                            <div className="mb-6">
                                <label className="block text-sm font-medium text-slate-300 mb-2">
                                    Genre
                                </label>
                                <select
                                    value={genreFilter}
                                    onChange={(e) => setGenreFilter(e.target.value)}
                                    className="input"
                                >
                                    <option value="">All Genres</option>
                                    {genres.map((genre) => (
                                        <option key={genre} value={genre}>
                                            {genre}
                                        </option>
                                    ))}
                                </select>
                            </div>

                            {/* Year Filter */}
                            <div className="mb-6">
                                <Input
                                    label="Year"
                                    type="number"
                                    placeholder="e.g., 2020"
                                    value={yearFilter}
                                    onChange={(e) => setYearFilter(e.target.value)}
                                />
                            </div>

                            {/* Reset Button */}
                            <Button
                                variant="secondary"
                                onClick={handleReset}
                                className="w-full"
                            >
                                Reset Filters
                            </Button>
                        </div>
                    </motion.aside>

                    {/* Books Grid */}
                    <div className="lg:col-span-3">
                        {loading ? (
                            <div className="flex justify-center py-20">
                                <Spinner size="lg" />
                            </div>
                        ) : books.length === 0 ? (
                            <motion.div
                                initial={{ opacity: 0 }}
                                animate={{ opacity: 1 }}
                                className="text-center py-20"
                            >
                                <div className="text-6xl mb-4">📚</div>
                                <h3 className="text-2xl font-bold text-white mb-2">
                                    No books found
                                </h3>
                                <p className="text-slate-400">
                                    Try adjusting your filters
                                </p>
                            </motion.div>
                        ) : (
                            <>
                                <div className="mb-6 text-slate-400">
                                    Found {books.length} book{books.length !== 1 ? 's' : ''}
                                </div>
                                <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
                                    {books.map((book) => (
                                        <BookCard key={book.id_book} book={book} />
                                    ))}
                                </div>
                            </>
                        )}
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Catalog;
