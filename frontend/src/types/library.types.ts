export interface Issue {
    id_issue: number;
    id_user: number;
    id_copy: number;
    issue_date: string;
    return_date?: string;
    status: string;
}

export interface Reservation {
    id_reservation: number;
    id_user: number;
    id_copy: number;
    reservation_date: string;
    expiration_date: string;
}

export interface Fine {
    id_fine: number;
    id_issue: number;
    amount: number;
    paid: boolean;
}
