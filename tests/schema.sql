-- CUSTOMERS
CREATE TABLE IF NOT EXISTS customers (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name   VARCHAR(100) NOT NULL,
    email       VARCHAR(255) NOT NULL UNIQUE,
    created_at  TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- RECIPIENTS
CREATE TABLE IF NOT EXISTS recipients (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id    INTEGER NOT NULL,
    full_name      VARCHAR(100) NOT NULL,
    account_number VARCHAR(50) NOT NULL,
    created_at     TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

    UNIQUE (customer_id, account_number),
    UNIQUE (id, customer_id),

    FOREIGN KEY (customer_id)
        REFERENCES customers(id) ON DELETE CASCADE
);

-- TRANSFERS
CREATE TABLE IF NOT EXISTS transfers (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id  INTEGER NOT NULL,
    recipient_id INTEGER NOT NULL,
    amount       NUMERIC(12,2) NOT NULL CHECK (amount BETWEEN 10 AND 1000),
    fee          NUMERIC(12,2) NOT NULL CHECK (fee >= 2),
    total        NUMERIC(12,2) NOT NULL,
    status       VARCHAR(20) NOT NULL DEFAULT 'PENDING'
                 CHECK (status IN ('PENDING', 'PAID', 'FAILED', 'CANCELLED')),
    created_at   TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CHECK (total = amount + fee),

    FOREIGN KEY (customer_id)
        REFERENCES customers(id),

    FOREIGN KEY (recipient_id, customer_id)
        REFERENCES recipients(id, customer_id)
);

-- INDEXES
CREATE INDEX IF NOT EXISTS idx_transfers_customer_created
ON transfers (customer_id, created_at DESC);

CREATE INDEX IF NOT EXISTS idx_transfers_status_created
ON transfers (status, created_at);