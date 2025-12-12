export interface Book {
    id_book: number;
    title: string;
    author: string;
    year?: number;
    genre?: string;
    isbn?: string;
    description?: string;
    image_url?: string;
    is_offline: boolean;
}

export interface BookCreate {
    title: string;
    author: string;
    year?: number;
    genre?: string;
    isbn?: string;
    description?: string;
    image_url?: string;
    is_offline?: boolean;
}

export interface BookCopy {
    id_copy: number;
    id_book: number;
    inventory_code: string;
    status: 'Available' | 'Issued';
}
