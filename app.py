
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from datetime import date

st.set_page_config(page_title="Astrolab | Operaciones 2027", page_icon="🧬", layout="wide")

PURPLE = "#5B3DF5"
NAVY = "#102F46"
TEAL = "#0D7C86"

st.markdown(f"""
<style>
.stApp {{background:#F5F7FB;}}
.block-container {{padding-top:1.3rem;}}
.hero {{background:linear-gradient(120deg,{NAVY},#184D63);color:white;padding:1.5rem 1.7rem;border-radius:18px;margin-bottom:1rem}}
.hero h1 {{margin:0;font-size:2rem}}
.hero p {{margin:.4rem 0 0;color:#DCEAF0}}
.finding {{background:white;border:1px solid #DCE5E9;border-left:5px solid {TEAL};border-radius:12px;padding:.8rem .9rem;margin-bottom:.55rem}}
.finding.warn {{border-left-color:#C4871A}}
.finding.bad {{border-left-color:#B43B46}}
.finding.good {{border-left-color:#177A58}}
div[data-testid="stMetric"] {{background:white;border:1px solid #E1E8EC;padding:.8rem;border-radius:14px}}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<div style="font-size:.72rem;text-transform:uppercase;letter-spacing:.08em;font-weight:800;color:#C8D8E0">Astrolab Biotecnología · Operación 2027</div>
<h1>Dashboard de carga operativa + EDA</h1>
<p>Planeación, simulación y control por persona, actividad, subactividad, Biomatest, proyectos, procesos nuevos y publicaciones.</p>
</div>
""", unsafe_allow_html=True)

def base_catalog():
    rows = [
        ["Shadia","Biomatest","Extracción Biomatest","Extracción de ADN","Biomatest","Técnico laboratorio","Semanal",1.47,"Alta",False,True,"Biomatest","muestras","Referencia 2026: 2,66 muestras/h."],
        ["Vanesa","Biomatest","Extracción Biomatest","Extracción de ADN","Biomatest","Técnico laboratorio","Semanal",1.47,"Alta",False,True,"Biomatest","muestras","Referencia 2026: 2,66 muestras/h."],

        ["Shadia","Gestión operativa","Envíos y logística","Preparación de muestras; gestión del envío; entrega en portería","Operación Astrolab","Logística","Semanal",2.31,"Alta",False,True,"Operación Astrolab","envíos","Base 2027."],
        ["Vanesa","Gestión operativa","Envíos y logística","Preparación de muestras; gestión del envío; entrega en portería","Operación Astrolab","Logística","Semanal",2.31,"Alta",False,True,"Operación Astrolab","envíos","Base 2027."],

        ["Shadia","Gestión operativa","Inventarios","Inventario mensual; inventario completo trimestral","Operación Astrolab","Inventario y compras","Semanal",0.38,"Media",False,True,"Operación Astrolab","inventarios","2 h/mes + 4 h/trimestre."],
        ["Vanesa","Gestión operativa","Inventarios","Inventario mensual; inventario completo trimestral","Operación Astrolab","Inventario y compras","Semanal",0.38,"Media",False,True,"Operación Astrolab","inventarios","2 h/mes + 4 h/trimestre."],

        ["Shadia","Gestión operativa","Compras","Contacto proveedor; cotización; orden de compra; seguimiento","Operación Astrolab","Inventario y compras","Semanal",1.23,"Media",False,True,"Operación Astrolab","compras","32 compras × 3 h ÷ 9 meses."],
        ["Vanesa","Gestión operativa","Compras","Contacto proveedor; cotización; orden de compra; seguimiento","Operación Astrolab","Inventario y compras","Semanal",1.23,"Media",False,True,"Operación Astrolab","compras","32 compras × 3 h ÷ 9 meses."],

        ["Shadia","Proyectos científicos","Proyectos científicos · base","Preparación; cultivos; ensayos; análisis de datos; informes","Proyectos científicos","I+D / proyecto","Semanal",1.41,"Alta",False,True,"Proyecto científico","entregables","Base conocida; PREBEL pendiente de cuantificar."],
        ["Vanesa","Proyectos científicos","Proyectos científicos · base","Preparación; cultivos; ensayos; análisis de datos; informes","Proyectos científicos","I+D / proyecto","Semanal",1.41,"Alta",False,True,"Proyecto científico","entregables","Base conocida; PREBEL pendiente de cuantificar."],

        ["Shadia","Informes","Informes Ultra","Revisión de datos; armado del informe; revisión final","Biomatest Ultra","Datos e informes","Semanal",4.00,"Alta",False,True,"Biomatest Ultra","informes","4 h/semana."],
        ["Shadia","Publicaciones","Artículos científicos","Búsqueda bibliográfica; lectura y síntesis; análisis; figuras y tablas; redacción; revisión","Operación Astrolab","Científico / escritura","Semanal",2.00,"Media",False,True,"Operación Astrolab","artículos","2 h/semana."],
        ["Shadia","Proyectos científicos","Alpina","Diseño del estudio; cotización de cajas; insumos; comité de ética","Alpina","I+D / proyecto","Semanal",2.00,"Alta",False,True,"Alpina","entregables","2 h/semana."],
        ["Shadia","Publicaciones","Artículo comercial","Estructura; redacción; revisión","Área comercial","Científico / escritura","Mensual",0.173,"Baja",False,True,"Operación Astrolab","artículos","45 min/mes."],
        ["Shadia","Administración","Temas contables","Soportes; seguimiento; conciliaciones; coordinación contable","Operación Astrolab","Administrativo","Semanal",5.00,"Alta",False,False,"Operación Astrolab","gestiones","5 h/semana."],
        ["Shadia","Astrobiotics","Astrobiotics","Estandarización; preparación de mezclas; control de lote; MVP / lanzamiento","Astrobiotics","Producto / producción","Diaria",10.00,"Alta",False,True,"Astrobiotics","lotes","2 h/día × 5 días."],

        ["Vanesa","Publicaciones","Artículos científicos","Búsqueda bibliográfica; lectura y síntesis; análisis; figuras y tablas; redacción; revisión","Operación Astrolab","Científico / escritura","Semanal",2.00,"Media",False,True,"Operación Astrolab","artículos","2 h/semana."],
        ["Vanesa","Proyectos científicos","Alpina","Diseño del estudio; cotización de cajas; insumos; comité de ética","Alpina","I+D / proyecto","Semanal",2.00,"Alta",False,True,"Alpina","entregables","2 h/semana."],
        ["Vanesa","Cepario","Desarrollo del cepario","Planeación; activación; mantenimiento; registro y trazabilidad","Cepario","Técnico laboratorio","Semanal",3.00,"Media",False,True,"Cepario","sesiones","Máximo previsto: 3 h/semana."],
        ["Vanesa","Publicaciones","Artículo comercial","Estructura; redacción; revisión","Área comercial","Científico / escritura","Mensual",0.173,"Baja",False,True,"Operación Astrolab","artículos","45 min/mes."],
        ["Vanesa","Sistegra","Sistegra","Gestión; seguimiento; documentación","Sistegra","Proyecto / soporte","Semanal",3.00,"Alta",False,True,"Sistegra","gestiones","3 h/semana."],
        ["Vanesa","Astrobiotics","Astrobiotics","Estandarización; preparación de mezclas; control de lote; MVP / lanzamiento","Astrobiotics","Producto / producción","Diaria",10.00,"Alta",False,True,"Astrobiotics","lotes","2 h/día × 5 días."],

        ["Shadia","Nuevo proceso","Proceso nuevo / ad hoc","Definir subactividad","Por definir","Nuevo proceso","Semanal",0.00,"Alta",True,True,"Por definir","unidades","Plantilla editable."],
        ["Vanesa","Nuevo proceso","Proceso nuevo / ad hoc","Definir subactividad","Por definir","Nuevo proceso","Semanal",0.00,"Alta",True,True,"Por definir","unidades","Plantilla editable."],
    ]
    cols = ["persona","frente","actividad","subactividades_posibles","proyecto_cliente","tipo_proceso","frecuencia","horas_plan_semana","prioridad","es_proceso_nuevo","productiva","grupo_operativo","unidad_salida","nota_fuente"]
    return pd.DataFrame(rows, columns=cols)

def split_sub(text):
    x = [v.strip() for v in str(text).split(";") if v.strip()]
    return x or ["Sin subactividad"]

def simulate(catalog, start_date, end_date, seed=42, variability=.12):
    rng = np.random.default_rng(seed)
    start, end = pd.Timestamp(start_date), pd.Timestamp(end_date)
    workdays = pd.bdate_range(start, end)
    if len(workdays) == 0:
        return pd.DataFrame()

    weeks = {}
    for d in workdays:
        monday = d - pd.to_timedelta(d.weekday(), unit="D")
        weeks.setdefault(monday, []).append(d)

    records = []
    for _, r in catalog.iterrows():
        wh = pd.to_numeric(r["horas_plan_semana"], errors="coerce")
        wh = float(wh) if pd.notna(wh) else 0
        if wh <= 0:
            continue

        freq = str(r["frecuencia"]).lower().strip()
        subs = split_sub(r["subactividades_posibles"])
        events = []

        if freq == "diaria":
            events = [(d, wh/5) for d in workdays]
        elif freq == "mensual":
            mh = wh*(52/12)
            for m in pd.period_range(start.to_period("M"), end.to_period("M"), freq="M"):
                ds = [d for d in workdays if d.to_period("M") == m]
                if ds:
                    events.append((ds[min(4, len(ds)-1)], mh))
        else:
            for _, ds in weeks.items():
                chosen = ds[int(rng.integers(0, len(ds)))]
                events.append((chosen, wh*(len(ds)/5)))

        for i,(d,plan) in enumerate(events):
            actual = round(max(.05, plan*np.clip(rng.normal(1, variability), .6, 1.6)), 2)
            p = rng.random()
            if p < .90:
                state, pending = "Completada", 0.0
            elif p < .98:
                state = "En curso"
                progress = rng.uniform(.45,.90)
                actual = round(max(.05,plan*progress),2)
                pending = round(max(plan-actual,0),2)
            else:
                state = "Bloqueada"
                actual = round(max(.05,plan*rng.uniform(.10,.40)),2)
                pending = round(max(plan-actual,0),2)

            units = np.nan
            if r["actividad"] == "Extracción Biomatest":
                units = int(max(1, round(actual*2.66)))

            records.append({
                "fecha":d,
                "anio":d.year,
                "mes":d.strftime("%Y-%m"),
                "semana_iso":int(d.isocalendar().week),
                "persona":r["persona"],
                "frente":r["frente"],
                "actividad":r["actividad"],
                "subactividad":subs[i % len(subs)],
                "proyecto_cliente":r["proyecto_cliente"],
                "grupo_operativo":r["grupo_operativo"],
                "tipo_proceso":r["tipo_proceso"],
                "frecuencia":r["frecuencia"],
                "prioridad":r["prioridad"],
                "es_proceso_nuevo":bool(r["es_proceso_nuevo"]),
                "productiva":bool(r["productiva"]),
                "horas_plan":round(plan,2),
                "horas_reales":actual,
                "horas_pendientes":pending,
                "desviacion_h":round(actual-plan,2),
                "desviacion_pct":round((actual/plan-1)*100,1) if plan else 0,
                "estado":state,
                "unidades":units,
                "unidad_salida":r["unidad_salida"],
                "capacidad_nominal_dia":8.0,
                "reserva_dia":2.0,
                "capacidad_programable_dia":6.0,
                "fuente":"Simulación sobre planeación Astrolab 2027",
                "nota_fuente":r["nota_fuente"],
            })

    df = pd.DataFrame(records)
    if df.empty:
        return df
    return df.sort_values(["fecha","persona","actividad"]).reset_index(drop=True)

def capacity_summary(df):
    if df.empty:
        return pd.DataFrame()
    workdays = len(pd.bdate_range(df["fecha"].min(),df["fecha"].max()))
    out=[]
    for p in sorted(df["persona"].unique()):
        sub=df[df["persona"]==p]
        real=sub["horas_reales"].sum()
        pend=sub["horas_pendientes"].sum()
        programmable=workdays*6
        out.append({
            "persona":p,
            "horas_reales":real,
            "horas_pendientes":pend,
            "carga_total":real+pend,
            "capacidad_programable":programmable,
            "utilizacion_pct":(real+pend)/programmable*100 if programmable else 0,
            "saldo_programable":programmable-real-pend,
        })
    return pd.DataFrame(out)

def weekly_capacity(df):
    tmp=df.copy()
    tmp["semana"]=tmp["fecha"].dt.to_period("W-SUN").astype(str)
    g=tmp.groupby(["persona","semana"],as_index=False).agg(
        horas_reales=("horas_reales","sum"),
        horas_pendientes=("horas_pendientes","sum")
    )
    g["carga_total"]=g["horas_reales"]+g["horas_pendientes"]
    g["capacidad_programable"]=30.0
    g["utilizacion_pct"]=g["carga_total"]/30*100
    return g

def findings(df):
    out=[]
    cap=capacity_summary(df)
    if not cap.empty:
        top=cap.sort_values("utilizacion_pct",ascending=False).iloc[0]
        cls="bad" if top["utilizacion_pct"]>100 else "warn" if top["utilizacion_pct"]>=90 else "good"
        out.append((cls,f"<b>Mayor carga:</b> {top['persona']} está en {top['utilizacion_pct']:.1f}% de su capacidad programable."))
    act=df.groupby("actividad",as_index=False)["horas_reales"].sum().sort_values("horas_reales",ascending=False)
    if not act.empty:
        top=act.iloc[0]
        share=top["horas_reales"]/max(df["horas_reales"].sum(),1e-9)*100
        out.append(("",f"<b>Actividad dominante:</b> {top['actividad']} concentra {top['horas_reales']:.1f} h ({share:.1f}%)."))
    wk=weekly_capacity(df)
    over=wk[wk["utilizacion_pct"]>100]
    out.append(("bad" if len(over) else "good",
                f"<b>Capacidad semanal:</b> {'hay '+str(len(over))+' semanas-persona por encima de 30 h.' if len(over) else 'no aparecen semanas por encima de 30 h programables.'}"))
    nh=df.loc[df["es_proceso_nuevo"],"horas_reales"].sum()
    if nh>0:
        out.append(("warn",f"<b>Procesos nuevos:</b> consumen {nh:.1f} h y deben revisarse contra la capacidad comprometida."))
    return out

with st.expander("Supuestos 2027", expanded=False):
    st.markdown("""
- 40 h/semana nominales por persona.
- Reserva 25% = 10 h/semana.
- 30 h/semana programables por persona.
- Base cuantificada: 29,98 h/semana Shadia y 26,98 h/semana Vanesa.
- Equipo: 56,96 h/semana de 60 h programables.
- Biomatest 2026: 306 extracciones / 115 h = 2,66 muestras/h.
- PREBEL se deja fuera de la base fija hasta conocer cantidades.
""")

if "catalog" not in st.session_state:
    st.session_state.catalog=base_catalog()

st.markdown("### Catálogo maestro de actividades")
st.caption("Editable. Puedes agregar/eliminar filas. Para procesos nuevos usa horas > 0 y marca `es_proceso_nuevo`.")

catalog=st.data_editor(
    st.session_state.catalog,
    num_rows="dynamic",
    use_container_width=True,
    hide_index=True,
    column_config={
        "horas_plan_semana":st.column_config.NumberColumn("Horas plan / semana",min_value=0.0,step=.25,format="%.2f"),
        "es_proceso_nuevo":st.column_config.CheckboxColumn("Proceso nuevo"),
        "productiva":st.column_config.CheckboxColumn("Productiva"),
        "subactividades_posibles":st.column_config.TextColumn("Subactividades (;)",width="large"),
    }
)

st.sidebar.markdown("## Fuente")
mode=st.sidebar.radio("Modo",["Simular operación 2027","Cargar CSV real"])
with st.sidebar.expander("Parámetros",expanded=True):
    d0=st.date_input("Fecha inicial",date(2027,1,4))
    d1=st.date_input("Fecha final",date(2027,1,31))
    seed=st.number_input("Semilla",0,99999,42)
    variability=st.slider("Variabilidad",0,40,12,1)/100

c1,c2=st.columns(2)
with c1:
    gen=st.button("Generar / actualizar simulación",type="primary",use_container_width=True)
with c2:
    reset=st.button("Restaurar catálogo",use_container_width=True)

if reset:
    st.session_state.catalog=base_catalog()
    st.session_state.pop("data",None)
    st.rerun()

if mode=="Simular operación 2027":
    if d1<d0:
        st.error("Fecha final inválida.")
        st.stop()
    if gen or "data" not in st.session_state:
        st.session_state.catalog=catalog.copy()
        st.session_state.data=simulate(catalog,d0,d1,int(seed),variability)
    df=st.session_state.data.copy()
else:
    up=st.sidebar.file_uploader("CSV real",type=["csv"])
    if up is None:
        st.info("Carga un CSV.")
        st.stop()
    df=pd.read_csv(up)
    required={"fecha","persona","frente","actividad","subactividad","proyecto_cliente","tipo_proceso","horas_plan","horas_reales","horas_pendientes","estado"}
    missing=required-set(df.columns)
    if missing:
        st.error("Faltan columnas: "+", ".join(sorted(missing)))
        st.stop()
    df["fecha"]=pd.to_datetime(df["fecha"],errors="coerce")
    defaults={"es_proceso_nuevo":False,"productiva":True,"grupo_operativo":"Sin grupo","frecuencia":"No especificada","prioridad":"Media","unidades":np.nan,"unidad_salida":"unidades","desviacion_h":0.0,"desviacion_pct":0.0}
    for k,v in defaults.items():
        if k not in df.columns: df[k]=v
    if "semana_iso" not in df.columns: df["semana_iso"]=df["fecha"].dt.isocalendar().week

if df.empty:
    st.warning("No hay datos.")
    st.stop()

st.sidebar.markdown("## Filtros")
def multi(col,label):
    opts=sorted(df[col].dropna().unique())
    return st.sidebar.multiselect(label,opts,default=opts)

pf=multi("persona","Persona")
ff=multi("frente","Frente")
af=multi("actividad","Actividad")
tf=multi("tipo_proceso","Tipo de proceso")
sf=multi("estado","Estado")
nf=st.sidebar.selectbox("Proceso nuevo",["Todos","Solo nuevos","Excluir nuevos"])

f=df[df["persona"].isin(pf)&df["frente"].isin(ff)&df["actividad"].isin(af)&df["tipo_proceso"].isin(tf)&df["estado"].isin(sf)].copy()
if nf=="Solo nuevos": f=f[f["es_proceso_nuevo"]]
elif nf=="Excluir nuevos": f=f[~f["es_proceso_nuevo"]]

if f.empty:
    st.warning("Sin registros con los filtros actuales.")
    st.stop()

t1,t2,t3,t4,t5,t6,t7=st.tabs(["Resumen ejecutivo","EDA","Personas","Actividad y subactividad","Biomatest","Proyectos y procesos nuevos","Datos"])

with t1:
    cap=capacity_summary(f)
    total=f["horas_reales"].sum()
    pend=f["horas_pendientes"].sum()
    capacity=cap["capacidad_programable"].sum()
    util=(total+pend)/capacity*100 if capacity else 0
    saldo=capacity-total-pend

    k1,k2,k3,k4,k5=st.columns(5)
    k1.metric("Horas ejecutadas",f"{total:.1f} h")
    k2.metric("Horas pendientes",f"{pend:.1f} h")
    k3.metric("Capacidad programable",f"{capacity:.1f} h")
    k4.metric("Utilización",f"{util:.1f}%")
    k5.metric("Saldo",f"{saldo:.1f} h")

    a,b=st.columns([1.1,.9])
    with a:
        st.markdown("#### Hallazgos automáticos")
        for cls,txt in findings(f):
            st.markdown(f'<div class="finding {cls}">{txt}</div>',unsafe_allow_html=True)
    with b:
        cp=cap.copy()
        cp["estado"]=np.where(cp["utilizacion_pct"]>100,"Sobrecarga",np.where(cp["utilizacion_pct"]>=90,"Alta","Con capacidad"))
        fig=px.bar(cp,x="persona",y="utilizacion_pct",color="estado",text="utilizacion_pct",
                   color_discrete_map={"Sobrecarga":"#B43B46","Alta":"#C4871A","Con capacidad":TEAL},
                   labels={"persona":"","utilizacion_pct":"% capacidad","estado":""})
        fig.add_hline(y=100,line_dash="dash",line_color="#667681")
        fig.update_traces(texttemplate="%{text:.1f}%")
        st.plotly_chart(fig,use_container_width=True)

    act=f.groupby("actividad",as_index=False).agg(horas=("horas_reales","sum"),pendientes=("horas_pendientes","sum"))
    act["carga_total"]=act["horas"]+act["pendientes"]
    act=act.sort_values("carga_total").tail(12)
    fig=px.bar(act,x="carga_total",y="actividad",orientation="h",text="carga_total",labels={"actividad":"","carga_total":"Horas"})
    fig.update_traces(marker_color=PURPLE,texttemplate="%{text:.1f} h")
    st.plotly_chart(fig,use_container_width=True)

    wk=weekly_capacity(f)
    fig=px.line(wk,x="semana",y="carga_total",color="persona",markers=True,labels={"semana":"","carga_total":"Horas/semana"})
    fig.add_hline(y=30,line_dash="dash",line_color="#B43B46",annotation_text="30 h programables")
    st.plotly_chart(fig,use_container_width=True)

with t2:
    e1,e2,e3,e4=st.columns(4)
    e1.metric("Registros",len(f)); e2.metric("Actividades",f["actividad"].nunique()); e3.metric("Subactividades",f["subactividad"].nunique()); e4.metric("Proyectos",f["proyecto_cliente"].nunique())
    c1,c2=st.columns(2)
    with c1:
        st.plotly_chart(px.histogram(f,x="horas_reales",color="persona",nbins=25,marginal="box",title="Distribución de horas"),use_container_width=True)
    with c2:
        fig=px.scatter(f,x="horas_plan",y="horas_reales",color="persona",symbol="estado",hover_data=["actividad","subactividad","proyecto_cliente"],title="Plan vs ejecución")
        mx=max(f["horas_plan"].max(),f["horas_reales"].max(),1)
        fig.add_shape(type="line",x0=0,y0=0,x1=mx,y1=mx,line=dict(dash="dash",color="#667681"))
        st.plotly_chart(fig,use_container_width=True)
    c3,c4=st.columns(2)
    with c3:
        fig=px.box(f,x="tipo_proceso",y="horas_reales",color="tipo_proceso",points="outliers",title="Variabilidad por tipo")
        fig.update_layout(showlegend=False,xaxis_tickangle=-30)
        st.plotly_chart(fig,use_container_width=True)
    with c4:
        by=f.groupby("tipo_proceso",as_index=False)["horas_reales"].sum()
        st.plotly_chart(px.pie(by,names="tipo_proceso",values="horas_reales",hole=.55,title="Distribución del tiempo"),use_container_width=True)

with t3:
    cap=capacity_summary(f)
    st.dataframe(cap.round(2),use_container_width=True,hide_index=True)
    c1,c2=st.columns(2)
    with c1:
        mix=f.groupby(["persona","tipo_proceso"],as_index=False)["horas_reales"].sum()
        st.plotly_chart(px.bar(mix,x="persona",y="horas_reales",color="tipo_proceso",barmode="stack",title="Mix de trabajo"),use_container_width=True)
    with c2:
        tree=f.groupby(["persona","actividad"],as_index=False)["horas_reales"].sum()
        st.plotly_chart(px.treemap(tree,path=["persona","actividad"],values="horas_reales",title="Concentración de actividades"),use_container_width=True)

with t4:
    detail=f.groupby(["frente","actividad","subactividad"],as_index=False).agg(horas_reales=("horas_reales","sum"),horas_pendientes=("horas_pendientes","sum"),registros=("actividad","size"))
    detail["carga_total"]=detail["horas_reales"]+detail["horas_pendientes"]
    st.plotly_chart(px.treemap(detail,path=["frente","actividad","subactividad"],values="carga_total",color="horas_reales",color_continuous_scale="Purples",title="Mapa de carga"),use_container_width=True)
    st.dataframe(detail.sort_values("carga_total",ascending=False),use_container_width=True,hide_index=True)

with t5:
    bio=f[f["frente"]=="Biomatest"].copy()
    if bio.empty:
        st.info("No hay Biomatest con los filtros actuales.")
    else:
        h=bio["horas_reales"].sum()
        samples=pd.to_numeric(bio["unidades"],errors="coerce").sum(min_count=1)
        prod=samples/h if h and pd.notna(samples) else np.nan
        b1,b2,b3,b4=st.columns(4)
        b1.metric("Horas extracción",f"{h:.1f} h")
        b2.metric("Muestras estimadas",f"{samples:.0f}" if pd.notna(samples) else "—")
        b3.metric("Productividad",f"{prod:.2f} muestras/h" if pd.notna(prod) else "—")
        b4.metric("Referencia 2026","2,66 muestras/h")
        byw=bio.groupby(["semana_iso","persona"],as_index=False).agg(horas=("horas_reales","sum"))
        st.plotly_chart(px.bar(byw,x="semana_iso",y="horas",color="persona",barmode="group",title="Biomatest por semana"),use_container_width=True)

with t6:
    proj=f.groupby(["proyecto_cliente","persona"],as_index=False).agg(horas=("horas_reales","sum"),pendientes=("horas_pendientes","sum"))
    proj["carga_total"]=proj["horas"]+proj["pendientes"]
    fig=px.bar(proj,x="proyecto_cliente",y="carga_total",color="persona",barmode="stack",title="Carga por proyecto / operación")
    fig.update_layout(xaxis_tickangle=-30)
    st.plotly_chart(fig,use_container_width=True)

    st.markdown("#### Procesos nuevos")
    new=f[f["es_proceso_nuevo"]]
    if new.empty:
        st.info("No hay procesos nuevos activos. Edítalos en el catálogo y asigna horas > 0.")
    else:
        st.dataframe(new.groupby(["persona","actividad","subactividad"],as_index=False).agg(horas=("horas_reales","sum"),pendientes=("horas_pendientes","sum")),use_container_width=True,hide_index=True)

with t7:
    st.dataframe(f,use_container_width=True,hide_index=True,height=520)
    st.download_button("Descargar datos filtrados CSV",f.to_csv(index=False).encode("utf-8-sig"),"astrolab_operaciones_2027.csv","text/csv",use_container_width=True)
    st.download_button("Descargar catálogo CSV",catalog.to_csv(index=False).encode("utf-8-sig"),"astrolab_catalogo_2027.csv","text/csv",use_container_width=True)

st.divider()
st.caption("La simulación se basa en la planeación Astrolab 2027. Los datos simulados no son ejecución real; el modo CSV permite usar el mismo dashboard con datos reales.")
