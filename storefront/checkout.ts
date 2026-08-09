import { CartLine, Db, lineCount, loadCart } from "./cart";

export async function summarise(db: Db, userId: string): Promise<string> {
  const lines: CartLine[] = await loadCart(db, userId);
  return `${lineCount(lines)} item(s)`;
}
