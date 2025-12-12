import api from './api';
import { UserLogin, UserCreate, AuthToken, User } from '../types/user.types';

export const authService = {
    async login(credentials: UserLogin): Promise<AuthToken> {
        const response = await api.post<AuthToken>('/auth/login', credentials);
        if (response.data.access_token) {
            localStorage.setItem('access_token', response.data.access_token);
        }
        return response.data;
    },

    async register(userData: UserCreate): Promise<AuthToken> {
        const response = await api.post<AuthToken>('/auth/register', userData);
        if (response.data.access_token) {
            localStorage.setItem('access_token', response.data.access_token);
        }
        return response.data;
    },

    async getCurrentUser(): Promise<User> {
        const response = await api.get<User>('/users/me');
        localStorage.setItem('user', JSON.stringify(response.data));
        return response.data;
    },

    logout() {
        localStorage.removeItem('access_token');
        localStorage.removeItem('user');
    },

    isAuthenticated(): boolean {
        return !!localStorage.getItem('access_token');
    },

    getStoredUser(): User | null {
        const userStr = localStorage.getItem('user');
        return userStr ? JSON.parse(userStr) : null;
    },
};
