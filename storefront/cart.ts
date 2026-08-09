export interface CartLine {
  sku: string;
  unitPrice: number;
  quantity: number;
}

export interface Db {
  query(sql: string, params: unknown[]): Promise<CartLine[]>;
}

export async function loadCart(db: Db, userId: string): Promise<CartLine[]> {
  return db.query("select sku, unit_price, quantity from carts where user_id = $1", [userId]);
}

export function lineCount(lines: CartLine[]): number {
  return lines.reduce((total, line) => total + line.quantity, 0);
}

export function formatRupees(paise: number): string {
  return `Rs ${(paise / 100).toFixed(2)}`;
}
