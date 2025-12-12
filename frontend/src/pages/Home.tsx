import React, { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import { Swiper, SwiperSlide } from 'swiper/react';
import { Autoplay, Pagination, EffectFade } from 'swiper/modules';
import { Link } from 'react-router-dom';
import BookCard from '../components/BookCard';
import Button from '../components/ui/Button';
import Spinner from '../components/ui/Spinner';
import { bookService } from '../services/book.service';
import { Book } from '../types/book.types';

import 'swiper/css';
import 'swiper/css/pagination';
import 'swiper/css/effect-fade';

const Home: React.FC = () => {
    const [featuredBooks, setFeaturedBooks] = useState<Book[]>([]);
    const [newBooks, setNewBooks] = useState<Book[]>([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        loadBooks();
    }, []);

    const loadBooks = async () => {
        try {
            const all = await bookService.getBooks({ limit: 12 });
            setFeaturedBooks(all.slice(0, 6));
            setNewBooks(all.slice(6, 12));
        } catch (error) {
            console.error('Error loading books:', error);
        } finally {
            setLoading(false);
        }
    };

    const heroSlides = [
        {
            title: 'Discover Your Next Great Read',
            subtitle: 'Browse thousands of books across all genres',
            image: 'https://images.unsplash.com/photo-1507842217343-583bb7270b66?w=1920&h=1080&fit=crop',
        },
        {
            title: 'Reserve Books Online',
            subtitle: 'Easy reservation system for your convenience',
            image: 'https://images.unsplash.com/photo-1521587760476-6c12a4b040da?w=1920&h=1080&fit=crop',
        },
        {
            title: 'Manage Your Library',
            subtitle: 'Track your borrowed books and reservations',
            image: 'https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=1920&h=1080&fit=crop',
        },
    ];

    return (
        <div className="min-h-screen">
            {/* Hero Section with Slider */}
            <section className="relative h-[600px] md:h-[700px]">
                <Swiper
                    modules={[Autoplay, Pagination, EffectFade]}
                    effect="fade"
                    autoplay={{ delay: 5000, disableOnInteraction: false }}
                    pagination={{ clickable: true }}
                    loop={true}
                    className="h-full"
                >
                    {heroSlides.map((slide, index) => (
                        <SwiperSlide key={index}>
                            <div className="relative h-full">
                                {/* Background Image */}
                                <div
                                    className="absolute inset-0 bg-cover bg-center"
                                    style={{ backgroundImage: `url(${slide.image})` }}
                                >
                                    <div className="absolute inset-0 bg-gradient-to-r from-dark-900 via-dark-900/80 to-transparent"></div>
                                </div>

                                {/* Content */}
                                <div className="relative h-full container-custom flex items-center">
                                    <motion.div
                                        initial={{ opacity: 0, x: -50 }}
                                        animate={{ opacity: 1, x: 0 }}
                                        transition={{ duration: 0.8 }}
                                        className="max-w-2xl"
                                    >
                                        <h1 className="text-5xl md:text-7xl font-display font-black text-white mb-6 leading-tight">
                                            {slide.title}
                                        </h1>
                                        <p className="text-xl md:text-2xl text-slate-300 mb-8">
                                            {slide.subtitle}
                                        </p>
                                        <div className="flex gap-4">
                                            <Link to="/catalog">
                                                <Button variant="primary" className="text-lg">
                                                    Browse Catalog
                                                </Button>
                                            </Link>
                                            <Link to="/register">
                                                <Button variant="outline" className="text-lg">
                                                    Get Started
                                                </Button>
                                            </Link>
                                        </div>
                                    </motion.div>
                                </div>
                            </div>
                        </SwiperSlide>
                    ))}
                </Swiper>
            </section>

            {/* Featured Books Section */}
            <section className="section bg-dark-900">
                <div className="container-custom">
                    <motion.div
                        initial={{ opacity: 0, y: 20 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        className="text-center mb-12"
                    >
                        <h2 className="text-4xl md:text-5xl font-display font-bold text-white mb-4">
                            Featured Books
                        </h2>
                        <p className="text-xl text-slate-400">
                            Handpicked selections from our collection
                        </p>
                    </motion.div>

                    {loading ? (
                        <Spinner size="lg" />
                    ) : (
                        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-8">
                            {featuredBooks.map((book) => (
                                <BookCard key={book.id_book} book={book} />
                            ))}
                        </div>
                    )}

                    <div className="text-center mt-12">
                        <Link to="/catalog">
                            <Button variant="primary" className="text-lg">
                                View All Books
                            </Button>
                        </Link>
                    </div>
                </div>
            </section>

            {/* New Arrivals Section */}
            <section className="section bg-dark-800">
                <div className="container-custom">
                    <motion.div
                        initial={{ opacity: 0, y: 20 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        className="text-center mb-12"
                    >
                        <h2 className="text-4xl md:text-5xl font-display font-bold text-white mb-4">
                            New Arrivals
                        </h2>
                        <p className="text-xl text-slate-400">
                            Check out our latest additions
                        </p>
                    </motion.div>

                    {loading ? (
                        <Spinner size="lg" />
                    ) : (
                        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-8">
                            {newBooks.map((book) => (
                                <BookCard key={book.id_book} book={book} />
                            ))}
                        </div>
                    )}
                </div>
            </section>

            {/* Features Section */}
            <section className="section bg-dark-900">
                <div className="container-custom">
                    <motion.div
                        initial={{ opacity: 0, y: 20 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        className="text-center mb-12"
                    >
                        <h2 className="text-4xl md:text-5xl font-display font-bold text-white mb-4">
                            Why Choose Us
                        </h2>
                    </motion.div>

                    <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
                        {[
                            {
                                icon: '📚',
                                title: 'Vast Collection',
                                description: 'Access thousands of books across all genres',
                            },
                            {
                                icon: '🚀',
                                title: 'Easy Reservation',
                                description: 'Reserve books online with just a few clicks',
                            },
                            {
                                icon: '📱',
                                title: 'User Dashboard',
                                description: 'Manage your books and reservations in one place',
                            },
                        ].map((feature, index) => (
                            <motion.div
                                key={index}
                                initial={{ opacity: 0, y: 20 }}
                                whileInView={{ opacity: 1, y: 0 }}
                                viewport={{ once: true }}
                                transition={{ delay: index * 0.1 }}
                                className="card p-8 text-center hover:shadow-2xl hover:shadow-primary-900/20 transition-all"
                            >
                                <div className="text-6xl mb-4">{feature.icon}</div>
                                <h3 className="text-2xl font-bold text-white mb-3">
                                    {feature.title}
                                </h3>
                                <p className="text-slate-400">{feature.description}</p>
                            </motion.div>
                        ))}
                    </div>
                </div>
            </section>
        </div>
    );
};

export default Home;
