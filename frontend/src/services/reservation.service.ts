import api from './api';
import { Reservation } from '../types/library.types';

export const reservationService = {
    async getReservations(): Promise<Reservation[]> {
        const response = await api.get<Reservation[]>('/reservations');
        return response.data;
    },

    async createReservation(id_copy: number): Promise<Reservation> {
        const response = await api.post<Reservation>('/reservations', {
            id_user: 0, // Will be set by backend from token
            id_copy,
        });
        return response.data;
    },

    async cancelReservation(id: number): Promise<void> {
        await api.delete(`/reservations/${id}`);
    },
};
