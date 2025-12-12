import api from './api';
import { Book, BookCreate } from '../types/book.types';

export const bookService = {
    async getBooks(params?: {
        search?: string;
        genre?: string;
        year?: number;
        skip?: number;
        limit?: number;
    }): Promise<Book[]> {
        const response = await api.get<Book[]>('/books', { params });
        return response.data;
    },

    async getBook(id: number): Promise<Book> {
        const response = await api.get<Book>(`/books/${id}`);
        return response.data;
    },

    async createBook(book: BookCreate): Promise<Book> {
        const response = await api.post<Book>('/books', book);
        return response.data;
    },

    async updateBook(id: number, book: Partial<BookCreate>): Promise<Book> {
        const response = await api.put<Book>(`/books/${id}`, book);
        return response.data;
    },

    async deleteBook(id: number): Promise<void> {
        await api.delete(`/books/${id}`);
    },
};
