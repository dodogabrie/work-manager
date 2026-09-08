"""sblocca i segmenti passati mai completati

Fino a ora la ri-simulazione congelava i giorni prima di oggi e ne persisteva
il congelamento come `locked`: un giorno passato diventava indistinguibile dal
lavoro davvero svolto e non era più riordinabile. Qui si ripulisce lo storico —
resta ancorato solo ciò che appartiene a un task completato.

Revision ID: a1c0f3b7d2e4
Revises: 6254df5d52b3
"""
from collections.abc import Sequence

from alembic import op

revision: str = 'a1c0f3b7d2e4'
down_revision: str | None = '6254df5d52b3'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.execute(
        """
        UPDATE planning_segments SET locked = false
        WHERE locked
          AND task_id IN (SELECT id FROM tasks WHERE completed_at IS NULL)
        """
    )


def downgrade() -> None:
    # I segmenti sono dati derivati: non si ricostruisce un flag sbagliato.
    pass
