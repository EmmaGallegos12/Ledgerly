"""Primer incremento de Ledgerly: registrar transacciones válidas en memoria."""

from datetime import date
from decimal import Decimal, InvalidOperation


VALID_TRANSACTION_TYPES = {"ingreso", "gasto"}


def parse_amount(raw_amount: str) -> Decimal:
    """Convierte texto a un monto monetario positivo y exacto."""
    try:
        amount = Decimal(raw_amount.strip())
    except (AttributeError, InvalidOperation) as error:
        raise ValueError("El monto debe ser un número válido.") from error

    if not amount.is_finite() or amount <= 0:
        raise ValueError("El monto debe ser mayor que cero.")

    return amount


def parse_date(raw_date: str | None) -> date:
    """Convierte una fecha ISO o usa la fecha de hoy cuando se omite."""
    if raw_date is None or not raw_date.strip():
        return date.today()

    try:
        return date.fromisoformat(raw_date.strip())
    except ValueError as error:
        raise ValueError("La fecha debe usar el formato YYYY-MM-DD.") from error


def create_transaction(
    transaction_type: str,
    amount: str,
    category: str,
    description: str = "",
    transaction_date: str | None = None,
) -> dict[str, str | Decimal | date]:
    """Valida los datos y construye una transacción nueva."""
    normalized_type = transaction_type.strip().lower()
    if normalized_type not in VALID_TRANSACTION_TYPES:
        raise ValueError("El tipo debe ser 'ingreso' o 'gasto'.")

    normalized_category = category.strip()
    if not normalized_category:
        raise ValueError("La categoría no puede estar vacía.")

    return {
        "tipo": normalized_type,
        "monto": parse_amount(amount),
        "fecha": parse_date(transaction_date),
        "categoria": normalized_category,
        "descripcion": description.strip(),
    }


def register_transaction(
    transactions: list[dict[str, str | Decimal | date]],
    transaction_type: str,
    amount: str,
    category: str,
    description: str = "",
    transaction_date: str | None = None,
) -> dict[str, str | Decimal | date]:
    """Crea una transacción válida y solo entonces la agrega al historial."""
    transaction = create_transaction(
        transaction_type=transaction_type,
        amount=amount,
        category=category,
        description=description,
        transaction_date=transaction_date,
    )
    transactions.append(transaction)
    return transaction


def main() -> None:
    """Solicita una transacción y muestra el resultado del registro."""
    transactions: list[dict[str, str | Decimal | date]] = []

    print("Ledgerly · Registrar transacción")
    transaction_type = input("Tipo (ingreso/gasto): ")
    amount = input("Monto: ")
    transaction_date = input("Fecha YYYY-MM-DD (Enter = hoy): ")
    category = input("Categoría: ")
    description = input("Descripción (opcional): ")

    try:
        transaction = register_transaction(
            transactions=transactions,
            transaction_type=transaction_type,
            amount=amount,
            category=category,
            description=description,
            transaction_date=transaction_date,
        )
    except ValueError as error:
        print(f"No se pudo registrar: {error}")
        return

    print("Transacción registrada:")
    print(
        f"{transaction['fecha']} | {transaction['tipo']} | "
        f"${transaction['monto']} | {transaction['categoria']} | "
        f"{transaction['descripcion']}"
    )


if __name__ == "__main__":
    main()