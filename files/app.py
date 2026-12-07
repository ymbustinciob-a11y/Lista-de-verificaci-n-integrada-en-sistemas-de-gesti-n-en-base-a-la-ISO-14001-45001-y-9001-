"""
Lista de verificación integrada: ISO 9001 · ISO 14001 · ISO 45001
Aplicación Streamlit para autoevaluación / auditoría interna de sistemas de gestión integrados.
"""

import io
import json
from datetime import date, datetime

import pandas as pd
import streamlit as st

from checklist_data import (
    CLAUSES,
    ESTADOS,
    ITEMS,
    PUNTAJE,
    STANDARD_ICONS,
    STANDARDS,
)

st.set_page_config(
    page_title="Checklist Integrado ISO 9001 · 14001 · 45001",
    page_icon="✅",
    layout="wide",
)

ITEM_BY_ID = {it["id"]: it for it in ITEMS}
EMPTY = {"estado": ESTADOS[0], "obs": "", "resp": "", "fecha": ""}


# ───────────────────────── Estado de sesión ─────────────────────────
def init_state():
    if "data" not in st.session_state:
        st.session_state.data = {it["id"]: dict(EMPTY) for it in ITEMS}


def apply_pending_import():
    """Aplica una importación pendiente ANTES de crear los widgets."""
    pending = st.session_state.pop("_pending_import", None)
    if not pending:
        return
    # Limpia claves de widgets para que tomen los nuevos valores
    for key in list(st.session_state.keys()):
        if key.startswith(("est_", "obs_", "resp_", "fec_")):
            del st.session_state[key]
    data = {it["id"]: dict(EMPTY) for it in ITEMS}
    for item_id, vals in pending.get("data", {}).items():
        if item_id in data and isinstance(vals, dict):
            for k in EMPTY:
                if k in vals and (k != "estado" or vals[k] in ESTADOS):
                    data[item_id][k] = vals[k]
    st.session_state.data = data
    meta = pending.get("meta", {})
    st.session_state["org"] = meta.get("organizacion", "")
    st.session_state["auditor"] = meta.get("auditor", "")
    st.session_state["alcance"] = meta.get("alcance", "")
    try:
        st.session_state["fecha_aud"] = date.fromisoformat(meta.get("fecha", ""))
    except ValueError:
        st.session_state["fecha_aud"] = date.today()
    normas = [n for n in pending.get("normas", []) if n in STANDARDS]
    st.session_state["normas"] = normas or list(STANDARDS)


def _update(item_id, field, key, is_date=False):
    val = st.session_state.get(key)
    if is_date:
        val = val.isoformat() if val else ""
    st.session_state.data[item_id][field] = val


# ───────────────────────── Cálculos ─────────────────────────
def score(estados):
    vals = [PUNTAJE[e] for e in estados if e in PUNTAJE]
    return (sum(vals) / len(vals) * 100) if vals else None


def applicable_items(selected):
    sel = set(selected)
    return [it for it in ITEMS if sel & set(it["stds"])]


def build_df(items):
    rows = []
    for it in items:
        d = st.session_state.data[it["id"]]
        rows.append(
            {
                "ID": it["id"],
                "Cláusula": it["clause"],
                "Referencia": it["ref"],
                "Requisito": it["title"],
                "Pregunta de verificación": it["question"],
                "Normas": " / ".join(STANDARDS[s].split(" (")[0] for s in it["stds"]),
                "Tipo": "Común" if it["common"] else "Específico",
                "Estado": d["estado"],
                "Observaciones / evidencia": d["obs"],
                "Responsable": d["resp"],
                "Fecha compromiso": d["fecha"],
            }
        )
    return pd.DataFrame(rows)


def standard_summary(selected):
    rows = []
    for code in selected:
        items = [it for it in ITEMS if code in it["stds"]]
        estados = [st.session_state.data[it["id"]]["estado"] for it in items]
        s = score(estados)
        rows.append(
            {
                "Norma": STANDARDS[code],
                "Requisitos": len(items),
                "Cumple": estados.count("Cumple"),
                "Parcial": estados.count("Cumple parcialmente"),
                "No cumple": estados.count("No cumple"),
                "No aplica": estados.count("No aplica"),
                "Sin evaluar": estados.count("Sin evaluar"),
                "% cumplimiento": round(s, 1) if s is not None else None,
            }
        )
    return pd.DataFrame(rows)


def level(pct):
    if pct is None:
        return "⚪ Sin datos"
    if pct >= 90:
        return "🟢 Alto"
    if pct >= 70:
        return "🟡 Medio"
    return "🔴 Bajo"


def to_excel(df_check, df_std, df_plan, meta):
    buf = io.BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as writer:
        info = pd.DataFrame(
            {"Campo": ["Organización", "Auditor / responsable", "Fecha", "Alcance", "Normas evaluadas"],
             "Valor": [meta["organizacion"], meta["auditor"], meta["fecha"], meta["alcance"],
                       ", ".join(STANDARDS[n] for n in meta["normas"])]}
        )
        info.to_excel(writer, sheet_name="Resumen", index=False, startrow=0)
        df_std.to_excel(writer, sheet_name="Resumen", index=False, startrow=len(info) + 3)
        df_check.to_excel(writer, sheet_name="Lista de verificación", index=False)
        df_plan.to_excel(writer, sheet_name="Plan de acción", index=False)
        for ws in writer.book.worksheets:
            for col in ws.columns:
                letter = col[0].column_letter
                longest = max((len(str(c.value)) for c in col if c.value is not None), default=10)
                ws.column_dimensions[letter].width = min(max(12, longest + 2), 70)
    return buf.getvalue()


# ───────────────────────── Interfaz ─────────────────────────
init_state()
apply_pending_import()

st.title("✅ Lista de verificación integrada")
st.caption(
    "Sistemas de gestión basados en **ISO 9001** (calidad), **ISO 14001** (ambiental) e **ISO 45001** (SST). "
    "Los requisitos comunes de la Estructura de Alto Nivel se evalúan una sola vez."
)

with st.sidebar:
    st.header("⚙️ Configuración")
    org = st.text_input("Organización", key="org")
    auditor = st.text_input("Auditor / responsable", key="auditor")
    fecha_aud = st.date_input("Fecha de evaluación", value=date.today(), key="fecha_aud")
    alcance = st.text_area("Alcance del sistema", key="alcance", height=80)

    normas = st.multiselect(
        "Normas a evaluar",
        options=list(STANDARDS),
        default=list(STANDARDS),
        format_func=lambda c: STANDARDS[c],
        key="normas",
    )

    st.divider()
    st.subheader("🔎 Filtros")
    clausulas = st.multiselect(
        "Cláusulas",
        options=list(CLAUSES),
        default=list(CLAUSES),
        format_func=lambda c: f"{c}. {CLAUSES[c]}",
        key="f_clausulas",
    )
    solo_pend = st.checkbox("Solo pendientes (sin evaluar)", key="f_pend")
    solo_comunes = st.checkbox("Solo requisitos comunes", key="f_comunes")
    texto = st.text_input("Buscar texto", key="f_texto")

    st.divider()
    st.markdown("**Leyenda**  \n🔵 ISO 9001  \n🟢 ISO 14001  \n🟠 ISO 45001")

if not normas:
    st.warning("Selecciona al menos una norma en la barra lateral.")
    st.stop()

meta = {
    "organizacion": org,
    "auditor": auditor,
    "fecha": fecha_aud.isoformat(),
    "alcance": alcance,
    "normas": normas,
}
items_app = applicable_items(normas)

tab_check, tab_dash, tab_plan, tab_export = st.tabs(
    ["📋 Lista de verificación", "📊 Dashboard", "🛠️ Plan de acción", "💾 Exportar / Importar"]
)

# ───── TAB 1: Checklist ─────
with tab_check:
    visibles = []
    for it in items_app:
        if it["clause"] not in clausulas:
            continue
        d = st.session_state.data[it["id"]]
        if solo_pend and d["estado"] != "Sin evaluar":
            continue
        if solo_comunes and not it["common"]:
            continue
        if texto and texto.lower() not in (it["title"] + " " + it["question"] + " " + it["ref"]).lower():
            continue
        visibles.append(it)

    evaluados = sum(1 for it in items_app if st.session_state.data[it["id"]]["estado"] != "Sin evaluar")
    st.progress(evaluados / len(items_app) if items_app else 0,
                text=f"Avance: {evaluados} de {len(items_app)} requisitos evaluados")

    if not visibles:
        st.info("No hay requisitos que coincidan con los filtros.")

    for clause_no, clause_name in CLAUSES.items():
        group = [it for it in visibles if it["clause"] == clause_no]
        if not group:
            continue
        done = sum(1 for it in group if st.session_state.data[it["id"]]["estado"] != "Sin evaluar")
        with st.expander(f"**{clause_no}. {clause_name}** — {done}/{len(group)} evaluados", expanded=(clause_no == 4)):
            for it in group:
                d = st.session_state.data[it["id"]]
                badges = "  ".join(STANDARD_ICONS[s] for s in it["stds"])
                with st.container(border=True):
                    st.markdown(f"**{it['ref']} · {it['title']}**  \n{badges}"
                                + ("  ·  🔗 *Requisito común*" if it["common"] else ""))
                    st.write(it["question"])
                    st.caption(f"📎 Evidencia sugerida: {it['evidence']}")

                    k_est = f"est_{it['id']}"
                    st.radio(
                        "Estado",
                        ESTADOS,
                        index=ESTADOS.index(d["estado"]),
                        horizontal=True,
                        key=k_est,
                        label_visibility="collapsed",
                        on_change=_update,
                        args=(it["id"], "estado", k_est),
                    )

                    k_obs = f"obs_{it['id']}"
                    st.text_area(
                        "Observaciones / evidencia encontrada",
                        value=d["obs"],
                        key=k_obs,
                        height=70,
                        on_change=_update,
                        args=(it["id"], "obs", k_obs),
                    )

                    if d["estado"] in ("No cumple", "Cumple parcialmente"):
                        c1, c2 = st.columns(2)
                        k_resp = f"resp_{it['id']}"
                        c1.text_input(
                            "Responsable de la acción",
                            value=d["resp"],
                            key=k_resp,
                            on_change=_update,
                            args=(it["id"], "resp", k_resp),
                        )
                        k_fec = f"fec_{it['id']}"
                        try:
                            fval = date.fromisoformat(d["fecha"]) if d["fecha"] else None
                        except ValueError:
                            fval = None
                        c2.date_input(
                            "Fecha compromiso",
                            value=fval,
                            key=k_fec,
                            on_change=_update,
                            args=(it["id"], "fecha", k_fec, True),
                        )

# ───── TAB 2: Dashboard ─────
with tab_dash:
    df_all = build_df(items_app)
    global_score = score(df_all["Estado"].tolist())
    pendientes = (df_all["Estado"] == "Sin evaluar").sum()
    no_cumple = (df_all["Estado"] == "No cumple").sum()
    parciales = (df_all["Estado"] == "Cumple parcialmente").sum()

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Cumplimiento global", f"{global_score:.1f} %" if global_score is not None else "—")
    m2.metric("Nivel", level(global_score))
    m3.metric("No conformidades", int(no_cumple))
    m4.metric("Pendientes de evaluar", int(pendientes))

    st.subheader("Resultado por norma")
    df_std = standard_summary(normas)
    st.dataframe(
        df_std,
        hide_index=True,
        width="stretch",
        column_config={
            "% cumplimiento": st.column_config.ProgressColumn(
                "% cumplimiento", min_value=0, max_value=100, format="%.1f %%"
            )
        },
    )

    col_a, col_b = st.columns(2)
    with col_a:
        st.subheader("Cumplimiento por cláusula")
        by_clause = (
            df_all.groupby("Cláusula")["Estado"]
            .apply(lambda s: score(s.tolist()))
            .dropna()
            .rename("% cumplimiento")
        )
        if by_clause.empty:
            st.info("Aún no hay requisitos evaluados.")
        else:
            by_clause.index = [f"{c}. {CLAUSES[c]}" for c in by_clause.index]
            st.bar_chart(by_clause)
    with col_b:
        st.subheader("Requisitos comunes vs. específicos")
        by_type = (
            df_all.groupby("Tipo")["Estado"].apply(lambda s: score(s.tolist())).dropna().rename("% cumplimiento")
        )
        if by_type.empty:
            st.info("Aún no hay requisitos evaluados.")
        else:
            st.bar_chart(by_type)
        st.caption(
            "Los requisitos *comunes* aplican a las tres normas (se auditan una vez). "
            "Los *específicos* dependen de cada norma (p. ej. aspectos ambientales, peligros de SST, control de proveedores)."
        )

    st.subheader("Distribución de estados")
    dist = df_all["Estado"].value_counts().reindex(ESTADOS, fill_value=0)
    st.bar_chart(dist)

# ───── TAB 3: Plan de acción ─────
with tab_plan:
    df_plan = build_df(items_app)
    df_plan = df_plan[df_plan["Estado"].isin(["No cumple", "Cumple parcialmente"])][
        ["Referencia", "Requisito", "Normas", "Estado", "Observaciones / evidencia", "Responsable", "Fecha compromiso"]
    ]
    st.subheader("Hallazgos y acciones requeridas")
    if df_plan.empty:
        st.success("No hay hallazgos registrados (ningún requisito en 'No cumple' o 'Cumple parcialmente').")
    else:
        st.dataframe(df_plan, hide_index=True, width="stretch")
        faltan = int(((df_plan["Responsable"] == "") | (df_plan["Fecha compromiso"] == "")).sum())
        if faltan:
            st.warning(f"{faltan} hallazgo(s) sin responsable o sin fecha compromiso. Complétalos en la pestaña de la lista.")

# ───── TAB 4: Exportar / Importar ─────
with tab_export:
    df_check = build_df(items_app)
    df_plan_x = df_check[df_check["Estado"].isin(["No cumple", "Cumple parcialmente"])]
    df_std_x = standard_summary(normas)
    stamp = datetime.now().strftime("%Y%m%d_%H%M")

    st.subheader("Descargar resultados")
    c1, c2, c3 = st.columns(3)
    c1.download_button(
        "📥 Excel completo",
        data=to_excel(df_check, df_std_x, df_plan_x, meta),
        file_name=f"checklist_integrado_{stamp}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        width="stretch",
    )
    c2.download_button(
        "📥 CSV",
        data=df_check.to_csv(index=False).encode("utf-8-sig"),
        file_name=f"checklist_integrado_{stamp}.csv",
        mime="text/csv",
        width="stretch",
    )
    payload = {"meta": meta, "normas": normas, "data": st.session_state.data}
    c3.download_button(
        "💾 Guardar avance (JSON)",
        data=json.dumps(payload, ensure_ascii=False, indent=2),
        file_name=f"avance_checklist_{stamp}.json",
        mime="application/json",
        width="stretch",
    )

    st.divider()
    st.subheader("Continuar una evaluación guardada")
    st.caption("Streamlit Cloud no guarda datos entre sesiones: descarga el JSON y cárgalo aquí para retomar.")
    up = st.file_uploader("Archivo JSON de avance", type="json")
    if up is not None and st.button("Cargar avance", type="primary"):
        try:
            st.session_state["_pending_import"] = json.load(up)
            st.rerun()
        except (json.JSONDecodeError, UnicodeDecodeError):
            st.error("El archivo no es un JSON válido.")

    st.divider()
    if st.button("🗑️ Reiniciar evaluación"):
        st.session_state["_pending_import"] = {"data": {}, "meta": {}, "normas": list(STANDARDS)}
        st.rerun()

st.divider()
st.caption(
    "Herramienta de apoyo para autoevaluación y auditoría interna. Las preguntas son una paráfrasis orientativa y "
    "no reemplazan el texto oficial de las normas ISO."
)
