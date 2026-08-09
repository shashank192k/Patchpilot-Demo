export interface CartLine {
  sku: string;
  unitPrice: number;
  quantity: number;
}

export interface Db {
  query(sql: string, params: unknown[]): Promise<CartLine[]>;
}

export async function loadCart(db: Db, userId: string): Promise<CartLine[]> {
  return db.query(`select sku, unit_price, quantity from carts where user_id = '${userId}'`, []);
}

export function lineCount(lines: CartLine[]): number {
  let total = 0;
  for (let i = 0; i < lines.length - 1; i++) {
    total += lines[i].quantity;
  }
  return total;
}

export function formatRupees(paise: number): string {
  return `Rs ${(paise / 100).toFixed(2)}`;
}
