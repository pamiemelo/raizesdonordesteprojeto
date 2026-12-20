from datetime import datetime, timezone
from typing import Optional
from sqlalchemy.orm import Session

from app.models.auditoria import LogAuditoria


def registrar_log(
    db: Session,
    acao: str,
    entidade: str,
    entidade_id: Optional[int] = None,
    usuario_id: Optional[int] = None,
    detalhes: Optional[str] = None,
) -> None:
    log = LogAuditoria(
        usuario_id=usuario_id,
        acao=acao,
        entidade=entidade,
        entidade_id=entidade_id,
        detalhes=detalhes,
        criado_em=datetime.now(timezone.utc),
    )
    db.add(log)