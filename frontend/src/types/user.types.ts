export interface User {
    id_user: number;
    name: string;
    email: string;
    phone?: string;
    registration_date: string;
    role: 'user' | 'admin';
}

export interface UserCreate {
    name: string;
    email: string;
    password: string;
    phone?: string;
    role?: 'user' | 'admin';
}

export interface UserLogin {
    email: string;
    password: string;
}

export interface AuthToken {
    access_token: string;
    token_type: string;
}
