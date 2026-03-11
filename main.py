import streamlit as st
from datetime import date, timedelta
from models.vehicle import Car, Bike
from manager import RentalManager
from utils import fmt_inr, cost_breakdown
from vehicle_images import vehicle_img_html
import io, pathlib
import bookings_live as blive

st.set_page_config(
    page_title="Nandha Rental Vehicle",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ══════════════════════════════════════════════════════════════════════════════
# CSS + Animations
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@400;500;600;700&family=Inter:wght@300;400;500&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* Background */
.stApp {
    background-color: #060818;
    background-image:
        radial-gradient(ellipse 80% 50% at 20% 0%,   rgba(255,140,0,0.18) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 100%, rgba(255,60,0,0.12)  0%, transparent 55%),
        radial-gradient(ellipse 50% 60% at 50% 50%,  rgba(20,10,60,0.6)   0%, transparent 70%);
    color: #e8e6e0;
}
/* Animated grid overlay */
.stApp::before {
    content: ''; position: fixed; inset: 0;
    background-image:
        linear-gradient(rgba(255,140,0,0.045) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255,140,0,0.045) 1px, transparent 1px);
    background-size: 48px 48px;
    animation: gridPulse 8s ease-in-out infinite;
    pointer-events: none; z-index: 0;
}
@keyframes gridPulse { 0%,100%{opacity:.6} 50%{opacity:1} }

/* Floating orb */
.stApp::after {
    content: ''; position: fixed;
    width:300px; height:300px;
    background: radial-gradient(circle, rgba(255,140,0,0.07) 0%, transparent 70%);
    border-radius:50%; top:10%; left:5%;
    animation: floatOrb 14s ease-in-out infinite;
    pointer-events:none; z-index:0;
}
@keyframes floatOrb {
    0%,100%{transform:translate(0,0) scale(1)}
    33%{transform:translate(60px,40px) scale(1.2)}
    66%{transform:translate(-30px,80px) scale(.9)}
}

h1,h2,h3 { font-family:'Rajdhani',sans-serif; }

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#0a0a1a 0%,#080816 100%) !important;
    border-right: 1px solid rgba(255,140,0,0.2);
}
section[data-testid="stSidebar"] * { color:#c9c6c0 !important; }

.brand-logo {
    font-family:'Rajdhani',sans-serif; font-size:26px; font-weight:700;
    letter-spacing:.04em;
    background:linear-gradient(90deg,#ff8c00,#ff4500);
    -webkit-background-clip:text; -webkit-text-fill-color:transparent;
    background-clip:text; line-height:1.1;
    animation: brandGlow 3s ease-in-out infinite;
}
@keyframes brandGlow { 0%,100%{filter:brightness(1)} 50%{filter:brightness(1.35)} }
.brand-tagline { font-size:11px; color:#6b6b7e !important; letter-spacing:.15em; text-transform:uppercase; margin-top:2px; }

/* Cards */
.vehicle-card {
    background: linear-gradient(135deg,rgba(18,18,32,.95) 0%,rgba(12,12,24,.98) 100%);
    border:1px solid rgba(255,140,0,.15); border-radius:16px;
    padding:20px; margin-bottom:16px;
    transition: border-color .3s, box-shadow .3s, transform .3s;
    backdrop-filter:blur(8px);
    animation: fadeSlideUp .45s ease both;
}
.vehicle-card:hover {
    border-color:rgba(255,140,0,.55);
    box-shadow:0 0 28px rgba(255,140,0,.13);
    transform:translateY(-3px);
}
.vehicle-card:nth-child(1){animation-delay:.05s}
.vehicle-card:nth-child(2){animation-delay:.10s}
.vehicle-card:nth-child(3){animation-delay:.15s}
.vehicle-card:nth-child(4){animation-delay:.20s}
.vehicle-card:nth-child(5){animation-delay:.25s}

@keyframes fadeSlideUp {
    from{opacity:0;transform:translateY(18px)}
    to{opacity:1;transform:translateY(0)}
}

.card-header {
    font-family:'Rajdhani',sans-serif; font-size:20px; font-weight:700;
    color:#f0f0ec; margin-bottom:8px; letter-spacing:.02em;
}

/* Badges */
.badge {
    display:inline-block; padding:3px 10px; border-radius:20px;
    font-size:11px; font-weight:600; margin-right:6px;
    letter-spacing:.04em; text-transform:uppercase;
    transition:transform .2s;
}
.badge:hover{transform:scale(1.08)}
.badge-available{background:#0d3320;color:#4ade80;border:1px solid #16a34a}
.badge-rented   {background:#3b1515;color:#f87171;border:1px solid #dc2626}
.badge-car      {background:#1a1a3e;color:#93c5fd;border:1px solid #3b82f6}
.badge-bike     {background:#2d1a00;color:#fbbf24;border:1px solid #d97706}
.badge-electric {background:#0d2b1a;color:#34d399;border:1px solid #059669}

/* Stat boxes */
.stat-box {
    background:linear-gradient(135deg,rgba(18,18,32,.95),rgba(12,12,24,.98));
    border:1px solid rgba(255,140,0,.2); border-radius:14px; padding:20px; text-align:center;
    backdrop-filter:blur(8px);
    transition:border-color .3s, box-shadow .3s, transform .3s;
    animation:fadeSlideUp .4s ease both;
}
.stat-box:hover{border-color:rgba(255,140,0,.6);box-shadow:0 0 30px rgba(255,140,0,.15);transform:translateY(-4px) scale(1.02)}
.stat-number{font-family:'Rajdhani',sans-serif;font-size:40px;font-weight:700;color:#ff8c00;line-height:1;animation:countUp .8s ease both}
@keyframes countUp{from{opacity:0;transform:translateY(10px) scale(.8)}to{opacity:1;transform:translateY(0) scale(1)}}
.stat-label{font-size:11px;color:#8b8b9e;margin-top:5px;text-transform:uppercase;letter-spacing:.1em}

/* Page titles */
.page-title{font-family:'Rajdhani',sans-serif;font-size:36px;font-weight:700;color:#f0f0ec;margin-bottom:4px;letter-spacing:.03em;animation:titleReveal .6s ease both}
@keyframes titleReveal{from{opacity:0;transform:translateX(-18px)}to{opacity:1;transform:translateX(0)}}
.page-subtitle{color:#8b8b9e;font-size:14px;margin-bottom:28px;animation:fadeIn .8s ease both .2s}
@keyframes fadeIn{from{opacity:0}to{opacity:1}}

/* Invoice */
.invoice-box{background:rgba(18,18,32,.95);border:1px solid rgba(255,140,0,.4);border-radius:16px;padding:24px;backdrop-filter:blur(8px);animation:fadeSlideUp .4s ease both}
.invoice-row{display:flex;justify-content:space-between;padding:7px 0;border-bottom:1px solid rgba(255,255,255,.06);font-size:14px;transition:background .2s, padding-left .2s}
.invoice-row:hover{background:rgba(255,140,0,.04);padding-left:4px}
.invoice-total{display:flex;justify-content:space-between;padding:14px 0 0;font-family:'Rajdhani',sans-serif;font-size:22px;font-weight:700;color:#ff8c00}

/* Success banner */
.success-banner{background:linear-gradient(90deg,rgba(5,46,22,.9),rgba(13,51,32,.9));border:1px solid #16a34a;border-radius:12px;padding:16px 20px;color:#4ade80;font-family:'Rajdhani',sans-serif;font-size:16px;letter-spacing:.02em;animation:successPop .5s cubic-bezier(.175,.885,.32,1.275) both}
@keyframes successPop{from{opacity:0;transform:scale(.92)}to{opacity:1;transform:scale(1)}}

/* Road animation */
.road-anim{width:100%;height:6px;background:linear-gradient(90deg,transparent 0%,transparent 40%,#ff8c00 40%,#ff8c00 60%,transparent 60%,transparent 100%);background-size:60px 100%;border-radius:3px;animation:roadMove 1.2s linear infinite;margin:6px 0 18px 0;opacity:.5}
@keyframes roadMove{from{background-position:0 0}to{background-position:60px 0}}

/* Live pulse dot */
.live-dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:#4ade80;margin-right:6px;animation:livePulse 1.5s ease-in-out infinite;vertical-align:middle}
@keyframes livePulse{0%,100%{opacity:1;transform:scale(1);box-shadow:0 0 0 0 rgba(74,222,128,.4)}50%{opacity:.8;transform:scale(1.2);box-shadow:0 0 0 6px rgba(74,222,128,0)}}

/* Inputs */
.stTextInput input,.stNumberInput input{background:rgba(18,18,32,.9)!important;border:1px solid rgba(255,140,0,.25)!important;color:#e8e6e0!important;border-radius:8px!important;transition:border-color .3s,box-shadow .3s!important}
.stTextInput input:focus,.stNumberInput input:focus{border-color:rgba(255,140,0,.7)!important;box-shadow:0 0 0 3px rgba(255,140,0,.1)!important}
.stDateInput input{background:rgba(18,18,32,.9)!important;color:#e8e6e0!important;border:1px solid rgba(255,140,0,.25)!important;border-radius:8px!important}

/* Buttons */
.stButton>button{background:linear-gradient(135deg,#ff8c00,#e05000)!important;color:#060818!important;border:none!important;border-radius:8px!important;font-family:'Rajdhani',sans-serif!important;font-weight:700!important;font-size:15px!important;letter-spacing:.05em!important;padding:10px 24px!important;transition:transform .2s,box-shadow .2s!important}
.stButton>button:hover{transform:translateY(-2px)!important;box-shadow:0 8px 24px rgba(255,140,0,.4)!important}

.stDownloadButton>button{background:linear-gradient(135deg,#1a3a6a,#0d2244)!important;color:#93c5fd!important;border:1px solid rgba(147,197,253,.3)!important;border-radius:8px!important;font-family:'Rajdhani',sans-serif!important;font-weight:700!important;font-size:15px!important;letter-spacing:.05em!important;transition:transform .2s,box-shadow .2s!important}
.stDownloadButton>button:hover{transform:translateY(-2px)!important;box-shadow:0 8px 20px rgba(147,197,253,.25)!important}

/* Tabs */
.stTabs [data-baseweb="tab"]{font-family:'Rajdhani',sans-serif;font-weight:600;font-size:15px;color:#8b8b9e;letter-spacing:.03em;transition:color .2s}
.stTabs [aria-selected="true"]{color:#ff8c00!important;border-bottom-color:#ff8c00!important}

::-webkit-scrollbar{width:6px}
::-webkit-scrollbar-track{background:#060818}
::-webkit-scrollbar-thumb{background:rgba(255,140,0,.3);border-radius:3px}
::-webkit-scrollbar-thumb:hover{background:rgba(255,140,0,.6)}

/* ══ 3D VEHICLE CARD ══════════════════════════════════════════════ */
.card3d-wrap {
    perspective: 900px;
    margin-bottom: 20px;
}
.card3d {
    background: linear-gradient(145deg, #10102a 0%, #0a0a1c 60%, #0d0d22 100%);
    border: 1px solid rgba(255,140,0,0.18);
    border-radius: 20px;
    padding: 0;
    overflow: hidden;
    position: relative;
    transition: transform 0.45s cubic-bezier(.23,1.12,.32,1), box-shadow 0.45s ease, border-color 0.3s;
    transform-style: preserve-3d;
    cursor: pointer;
}
.card3d:hover {
    transform: rotateY(-6deg) rotateX(3deg) translateY(-6px) scale(1.02);
    box-shadow:
        8px 16px 40px rgba(0,0,0,0.6),
        -2px -2px 20px rgba(255,140,0,0.15),
        inset 0 1px 0 rgba(255,255,255,0.06);
    border-color: rgba(255,140,0,0.55);
}
/* Shine overlay */
.card3d::before {
    content: '';
    position: absolute; inset: 0;
    background: linear-gradient(135deg,
        rgba(255,255,255,0.05) 0%,
        transparent 40%,
        transparent 60%,
        rgba(255,140,0,0.04) 100%);
    border-radius: 20px;
    pointer-events: none;
    z-index: 2;
    transition: opacity 0.3s;
}
.card3d:hover::before { opacity: 1.4; }

/* Bottom glow strip */
.card3d::after {
    content: '';
    position: absolute; bottom: 0; left: 10%; right: 10%; height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,140,0,0.4), transparent);
    border-radius: 0 0 20px 20px;
    z-index: 3;
}

/* Vehicle image area */
.card3d-img {
    background: linear-gradient(160deg, #0d0d20 0%, #070712 100%);
    padding: 16px 8px 8px;
    position: relative;
    overflow: hidden;
}
/* Ground reflection under vehicle */
.card3d-img::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0; height: 30px;
    background: linear-gradient(0deg, rgba(255,140,0,0.07) 0%, transparent 100%);
    pointer-events: none;
}
/* Spotlight */
.card3d-img::before {
    content: '';
    position: absolute;
    top: -20px; left: 50%;
    transform: translateX(-50%);
    width: 160px; height: 80px;
    background: radial-gradient(ellipse, rgba(255,200,80,0.12) 0%, transparent 70%);
    pointer-events: none;
}

/* Card body text */
.card3d-body { padding: 14px 18px 16px; position: relative; z-index: 1; }
.card3d-name {
    font-family: 'Rajdhani', sans-serif;
    font-size: 20px; font-weight: 700; color: #f0f0ec;
    letter-spacing: 0.03em; margin-bottom: 6px;
}
.card3d-meta { color: #8b8b9e; font-size: 12.5px; line-height: 1.7; }
.card3d-price {
    font-family: 'Rajdhani', sans-serif;
    font-size: 26px; font-weight: 700;
    background: linear-gradient(90deg, #ff8c00, #ffb347);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
}
/* Side edge 3D depth illusion */
.card3d-edge {
    position: absolute; top: 0; right: -1px; bottom: 0;
    width: 6px;
    background: linear-gradient(180deg,
        rgba(255,140,0,0.25) 0%,
        rgba(255,140,0,0.08) 50%,
        rgba(255,140,0,0.25) 100%);
    border-radius: 0 20px 20px 0;
    transition: width 0.3s, background 0.3s;
}
.card3d:hover .card3d-edge {
    width: 10px;
    background: linear-gradient(180deg,
        rgba(255,140,0,0.5) 0%,
        rgba(255,140,0,0.2) 50%,
        rgba(255,140,0,0.5) 100%);
}
/* Bottom depth edge */
.card3d-bot-edge {
    position: absolute; bottom: -1px; left: 0; right: 0;
    height: 5px;
    background: linear-gradient(90deg,
        rgba(255,140,0,0.15) 0%,
        rgba(255,140,0,0.35) 50%,
        rgba(255,140,0,0.15) 100%);
    border-radius: 0 0 20px 20px;
    transition: height 0.3s;
}
.card3d:hover .card3d-bot-edge { height: 8px; }
/* ═══════════════════════════════════════════════════════════════ */

</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# Notepad (TXT) saver
# ══════════════════════════════════════════════════════════════════════════════
BOOKINGS_TXT = pathlib.Path("bookings_log.txt")

def _sep():
    return "=" * 62 + "\n"

def save_booking_to_notepad(booking):
    v = booking.vehicle
    vd = (f"{v.fuel_type} | {'AC' if v.has_ac else 'No AC'} | {v.seat_count} seats"
          if isinstance(v, Car) else f"{v.engine_cc}cc | {v.bike_type}")
    lines = [
        _sep(),
        "  NANDHA RENTAL VEHICLE — BOOKING RECORD\n",
        _sep(),
        f"  Booking ID    : {booking.booking_id}\n",
        f"  Date Created  : {date.today()}\n",
        f"  Customer Name : {booking.customer_name}\n",
        f"  Phone         : {booking.customer_phone or 'N/A'}\n",
        f"  Vehicle       : {v.brand} {v.model} ({v.year}) [{v.vehicle_id}]\n",
        f"  Type          : {v.vehicle_type()} — {vd}\n",
        f"  Rental Start  : {booking.start_date}\n",
        f"  Rental End    : {booking.end_date}\n",
        f"  Duration      : {booking.duration_days()} day(s)\n",
        f"  Estimated Cost: {fmt_inr(booking.total_cost())}\n",
        f"  Status        : ACTIVE\n",
        _sep(), "\n",
    ]
    with open(BOOKINGS_TXT, "a", encoding="utf-8") as f:
        f.writelines(lines)

def save_return_to_notepad(booking):
    overdue = booking.overdue_days()
    lines = [
        _sep(),
        "  NANDHA RENTAL VEHICLE — RETURN RECORD\n",
        _sep(),
        f"  Booking ID    : {booking.booking_id}\n",
        f"  Customer Name : {booking.customer_name}\n",
        f"  Phone         : {booking.customer_phone or 'N/A'}\n",
        f"  Vehicle       : {booking.vehicle.brand} {booking.vehicle.model} [{booking.vehicle.vehicle_id}]\n",
        f"  Rental Period : {booking.start_date} → {booking.end_date}\n",
        f"  Actual Return : {booking.actual_return_date}\n",
        f"  Overdue Days  : {overdue if overdue else 'None'}\n",
        f"  Base Cost     : {fmt_inr(booking.total_cost())}\n",
    ]
    if overdue > 0:
        lines.append(f"  Late Surcharge: {fmt_inr(booking.vehicle.rate_per_day * 0.20 * overdue)}\n")
    lines += [
        f"  FINAL TOTAL   : {fmt_inr(booking.final_cost())}\n",
        f"  Status        : RETURNED\n",
        _sep(), "\n",
    ]
    with open(BOOKINGS_TXT, "a", encoding="utf-8") as f:
        f.writelines(lines)

def read_notepad():
    if not BOOKINGS_TXT.exists():
        return "(No bookings recorded yet.)"
    return BOOKINGS_TXT.read_text(encoding="utf-8")


# ══════════════════════════════════════════════════════════════════════════════
# PDF generator
# ══════════════════════════════════════════════════════════════════════════════
def generate_invoice_pdf(booking, final_cost=None, actual_return=None, overdue_days=0):
    from reportlab.lib.pagesizes import A4
    from reportlab.lib import colors
    from reportlab.lib.units import mm
    from reportlab.platypus import (SimpleDocTemplate, Table, TableStyle,
                                    Paragraph, Spacer, HRFlowable)
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.enums import TA_CENTER

    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4,
                            leftMargin=20*mm, rightMargin=20*mm,
                            topMargin=18*mm, bottomMargin=18*mm)

    OR = colors.HexColor("#ff8c00")
    CB = colors.HexColor("#13131f")
    TM = colors.HexColor("#f0f0ec")
    MU = colors.HexColor("#8b8b9e")
    RD = colors.HexColor("#ef5350")

    def ps(n,**k): return ParagraphStyle(n,**k)

    is_ret = actual_return is not None
    total  = final_cost if final_cost else booking.total_cost()
    base   = booking.total_cost()
    surch  = round(total-base,2) if overdue_days>0 else 0

    st2=[]
    st2.append(Paragraph("NANDHA RENTAL VEHICLE",ps("B",fontName="Helvetica-Bold",fontSize=26,textColor=OR,alignment=TA_CENTER)))
    st2.append(Paragraph("Premium Vehicle Rental Services",ps("T",fontName="Helvetica",fontSize=9,textColor=MU,alignment=TA_CENTER)))
    st2.append(Spacer(1,3*mm))
    st2.append(HRFlowable(width="100%",thickness=1.5,color=OR,spaceAfter=4*mm))
    st2.append(Paragraph("FINAL INVOICE" if is_ret else "BOOKING CONFIRMATION",
        ps("H",fontName="Helvetica-Bold",fontSize=14,textColor=TM,spaceBefore=4,spaceAfter=2,alignment=TA_CENTER)))
    st2.append(Spacer(1,3*mm))

    v  = booking.vehicle
    vd = f"{v.brand} {v.model} ({v.year})"
    vd += (f" | {v.fuel_type} | {'AC' if v.has_ac else 'No AC'} | {v.seat_count}s"
           if isinstance(v,Car) else f" | {v.engine_cc}cc | {v.bike_type}")

    info=[
        ["BOOKING ID",f"# {booking.booking_id}","DATE",str(date.today())],
        ["CUSTOMER",booking.customer_name,"PHONE",booking.customer_phone or "N/A"],
        ["VEHICLE",vd,"ID",v.vehicle_id],
        ["START",str(booking.start_date),"END",str(booking.end_date)],
        ["DURATION",f"{booking.duration_days()} day(s)","STATUS","RETURNED" if is_ret else "ACTIVE"],
    ]
    it=Table(info,colWidths=[32*mm,68*mm,28*mm,42*mm])
    it.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1),CB),("TEXTCOLOR",(0,0),(-1,-1),TM),
        ("TEXTCOLOR",(0,0),(0,-1),MU),("TEXTCOLOR",(2,0),(2,-1),MU),
        ("FONTNAME",(0,0),(0,-1),"Helvetica-Bold"),("FONTNAME",(2,0),(2,-1),"Helvetica-Bold"),
        ("FONTNAME",(1,0),(1,-1),"Helvetica"),("FONTNAME",(3,0),(3,-1),"Helvetica"),
        ("FONTSIZE",(0,0),(-1,-1),8.5),
        ("ROWBACKGROUNDS",(0,0),(-1,-1),[CB,colors.HexColor("#0f0f1c")]),
        ("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#1e1e35")),
        ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
        ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),
    ]))
    st2.append(it); st2.append(Spacer(1,5*mm))
    st2.append(Paragraph("COST BREAKDOWN",ps("S",fontName="Helvetica-Bold",fontSize=10,textColor=OR,spaceBefore=6,spaceAfter=3)))

    rows=[["DESCRIPTION","DAYS","RATE/DAY","AMOUNT"],
          [f"{v.brand} {v.model} Base Rental",str(booking.duration_days()),
           fmt_inr(v.rate_per_day),fmt_inr(v.rate_per_day*booking.duration_days())]]
    if isinstance(v,Car) and v.has_ac:
        rows.append(["AC Surcharge",str(booking.duration_days()),fmt_inr(v.ac_surcharge_per_day),fmt_inr(v.ac_surcharge_per_day*booking.duration_days())])
    elif isinstance(v,Bike) and booking.duration_days()>=7:
        d=v.rate_per_day*booking.duration_days()*v.weekly_discount_pct/100
        rows.append([f"Weekly Discount ({v.weekly_discount_pct}%)","—","—",f"- {fmt_inr(d)}"])
    if overdue_days>0:
        rows.append([f"Late Surcharge ({overdue_days}d×20%)",str(overdue_days),fmt_inr(v.rate_per_day*.2),fmt_inr(surch)])
    rows.append(["","","SUBTOTAL",fmt_inr(base)])
    if overdue_days>0: rows.append(["","","LATE SURCHARGE",fmt_inr(surch)])
    rows.append(["","","TOTAL DUE",fmt_inr(total)])

    ct=Table(rows,colWidths=[82*mm,16*mm,40*mm,32*mm])
    ct.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#1a1a2e")),
        ("TEXTCOLOR",(0,0),(-1,0),OR),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
        ("FONTSIZE",(0,0),(-1,0),8),("ALIGN",(0,0),(-1,0),"CENTER"),
        ("FONTNAME",(0,1),(-1,-3),"Helvetica"),("FONTSIZE",(0,1),(-1,-3),9),
        ("TEXTCOLOR",(0,1),(-1,-3),TM),
        ("ROWBACKGROUNDS",(0,1),(-1,-3),[CB,colors.HexColor("#0f0f1c")]),
        ("ALIGN",(1,1),(-1,-1),"RIGHT"),
        ("FONTNAME",(2,-3),(3,-3),"Helvetica-Bold"),("TEXTCOLOR",(2,-3),(3,-3),MU),
        ("BACKGROUND",(0,-1),(-1,-1),colors.HexColor("#1a1200")),
        ("TEXTCOLOR",(0,-1),(-1,-1),OR),("FONTNAME",(0,-1),(-1,-1),"Helvetica-Bold"),
        ("FONTSIZE",(0,-1),(-1,-1),12),("LINEABOVE",(0,-1),(-1,-1),1.5,OR),
        ("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#1e1e35")),
        ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
        ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),
    ]))
    st2.append(ct); st2.append(Spacer(1,5*mm))
    st2.append(HRFlowable(width="100%",thickness=.8,color=colors.HexColor("#1e1e35"),spaceAfter=3*mm))
    st2.append(Paragraph("Thank you for choosing <b>Nandha Rental Vehicle</b>! Drive safe. 🚗",
        ps("F",fontName="Helvetica",fontSize=9,textColor=MU,alignment=TA_CENTER)))
    st2.append(Paragraph("nandharentals.in  |  GST: 33XXXXX0000X1ZX",
        ps("FS",fontName="Helvetica",fontSize=8,textColor=colors.HexColor("#555566"),alignment=TA_CENTER)))

    doc.build(st2); buf.seek(0); return buf.read()


# ══════════════════════════════════════════════════════════════════════════════
# Session state
# ══════════════════════════════════════════════════════════════════════════════
if "manager"      not in st.session_state: st.session_state.manager      = RentalManager()
if "last_booking" not in st.session_state: st.session_state.last_booking = None
if "last_return"  not in st.session_state: st.session_state.last_return  = None
mgr = st.session_state.manager

# ── Write live log to bookings_live.txt on every load ────────────────────────
try:
    blive.write_full_log(mgr.bookings)
except Exception:
    pass  # never crash the app over file I/O


# ══════════════════════════════════════════════════════════════════════════════
# Sidebar
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div style="padding:12px 4px 8px 4px">
        <div class="brand-logo">🚗 NANDHA</div>
        <div class="brand-logo" style="font-size:18px;margin-top:-4px">RENTAL VEHICLE</div>
        <div class="brand-tagline">Premium Fleet Management</div>
    </div>""", unsafe_allow_html=True)
    st.markdown('<hr style="border-color:rgba(255,140,0,0.2);margin:8px 0 16px">', unsafe_allow_html=True)

    page = st.radio("Navigate", [
        "🏠  Dashboard",
        "🚘  Fleet",
        "📋  Book a Vehicle",
        "↩️  Return Vehicle",
        "📜  Booking History",
        "➕  Add Vehicle",
    ], label_visibility="collapsed")

    st.markdown('<hr style="border-color:rgba(255,140,0,0.15);margin:16px 0 12px">', unsafe_allow_html=True)
    rpt = mgr.fleet_report()
    st.markdown(f"""
    <div style="font-size:12px;line-height:2.2;color:#8b8b9e">
        <div><span class="live-dot"></span><b style="color:#e0e0e0">Fleet:</b> {rpt['total']} vehicles</div>
        <div>🟢 <b style="color:#4ade80">Available:</b> {rpt['available']}</div>
        <div>🔴 <b style="color:#f87171">On Rent:</b> {rpt['rented']}</div>
        <div>🚗 Cars: {rpt['cars']} &nbsp;·&nbsp; 🏍️ Bikes: {rpt['bikes']}</div>
    </div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: Dashboard
# ══════════════════════════════════════════════════════════════════════════════
if "Dashboard" in page:
    st.markdown('<div class="page-title">🏠 Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Welcome to Nandha Rental Vehicle — live fleet overview</div>', unsafe_allow_html=True)
    # ── Animated BMW + GT650 scene ──────────────────────────────────────────
    st.markdown("""
<style>
/* ── Scene wrapper ── */
.vehicle-scene {
    width:100%; height:150px; position:relative;
    background: linear-gradient(180deg,
        #060818 0%, #060818 52%,
        #0e0e0e 52%, #0e0e0e 56%,
        #111 56%, #111 100%);
    border-radius:16px; overflow:hidden;
    border:1px solid rgba(255,140,0,0.15);
    margin-bottom:24px;
}
/* Road surface */
.road-surface {
    position:absolute; bottom:0; left:0; right:0; height:64px;
    background: #111;
}
/* Dashed centre line */
.road-line {
    position:absolute; bottom:28px; left:0; right:0; height:4px;
    background: repeating-linear-gradient(
        90deg,
        rgba(255,200,0,0.6) 0px, rgba(255,200,0,0.6) 36px,
        transparent 36px, transparent 72px);
    animation: roadScroll 0.7s linear infinite;
}
@keyframes roadScroll {
    from { background-position: 0 0; }
    to   { background-position: -72px 0; }
}
/* Road edge lines */
.road-edge-top {
    position:absolute; bottom:58px; left:0; right:0; height:2px;
    background: rgba(255,255,255,0.08);
}
.road-edge-bot {
    position:absolute; bottom:2px; left:0; right:0; height:2px;
    background: rgba(255,255,255,0.06);
}
/* Stars */
.stars {
    position:absolute; top:0; left:0; right:0; height:52%;
    background-image:
        radial-gradient(1px 1px at  8% 25%, rgba(255,255,255,.55) 0%, transparent 100%),
        radial-gradient(1px 1px at 22% 15%, rgba(255,255,255,.40) 0%, transparent 100%),
        radial-gradient(1px 1px at 38% 30%, rgba(255,255,255,.60) 0%, transparent 100%),
        radial-gradient(1px 1px at 55% 10%, rgba(255,255,255,.35) 0%, transparent 100%),
        radial-gradient(1px 1px at 70% 28%, rgba(255,255,255,.50) 0%, transparent 100%),
        radial-gradient(1px 1px at 84% 18%, rgba(255,255,255,.45) 0%, transparent 100%),
        radial-gradient(1px 1px at 93% 35%, rgba(255,255,255,.30) 0%, transparent 100%),
        radial-gradient(2px 2px at 15% 40%, rgba(255,200,100,.25) 0%, transparent 100%),
        radial-gradient(2px 2px at 60% 38%, rgba(200,200,255,.20) 0%, transparent 100%);
}
/* Moon */
.moon {
    position:absolute; top:12px; right:80px;
    width:18px; height:18px; border-radius:50%;
    background: radial-gradient(circle at 35% 35%, #fffde7, #ffd54f);
    box-shadow: 0 0 12px rgba(255,220,80,.5);
}
/* Speed lines */
.speed-lines {
    position:absolute; top:55px; left:0; right:0; height:42px;
    background: repeating-linear-gradient(
        90deg,
        transparent 0px, transparent 160px,
        rgba(255,255,255,0.03) 160px, rgba(255,255,255,0.03) 200px);
    animation: speedLine 0.4s linear infinite;
}
@keyframes speedLine { from{background-position:0 0} to{background-position:-200px 0} }

/* ── BMW M4 SVG car ── */
.bmw-car {
    position:absolute; bottom:18px; left:-260px;
    width:240px; height:90px;
    animation: driveCar 6s linear infinite;
    filter: drop-shadow(0 6px 16px rgba(255,140,0,0.35));
}
@keyframes driveCar {
    0%   { left: -260px; }
    100% { left: calc(100% + 10px); }
}

/* ── GT650 bike SVG ── */
.gt650-bike {
    position:absolute; bottom:18px; left:-200px;
    width:170px; height:90px;
    animation: driveBike 4s linear infinite;
    animation-delay: 2.5s;
    filter: drop-shadow(0 4px 12px rgba(80,160,255,0.4));
}
@keyframes driveBike {
    0%   { left: -200px; }
    100% { left: calc(100% + 10px); }
}

/* Wheel spin */
.wheel-spin {
    transform-origin: center center;
    animation: spin 0.35s linear infinite;
}
</style>

<div class="vehicle-scene">
  <div class="stars"></div>
  <div class="moon"></div>
  <div class="road-surface"></div>
  <div class="road-edge-top"></div>
  <div class="road-line"></div>
  <div class="road-edge-bot"></div>
  <div class="speed-lines"></div>

  <!-- BMW M4 Coupe -->
  <svg class="bmw-car" viewBox="0 0 240 90" xmlns="http://www.w3.org/2000/svg">
    <!-- Shadow -->
    <ellipse cx="118" cy="86" rx="98" ry="5" fill="#000" opacity="0.5"/>
    <!-- Body low coupe -->
    <path d="M18 58 Q20 38 42 28 L72 16 Q100 8 138 8 L178 10 Q210 14 222 32 L228 58 Z"
          fill="#1a1a2e" stroke="#0d47a1" stroke-width="1.5"/>
    <!-- Blue metallic sheen -->
    <path d="M18 58 Q20 48 30 44 L228 44 L228 58 Z" fill="rgba(30,50,120,0.4)"/>
    <!-- Roof fastback -->
    <path d="M68 28 Q95 7 138 7 L178 9 Q206 13 218 28 Z" fill="#141428" stroke="#0d47a1" stroke-width="1"/>
    <!-- Windshield -->
    <path d="M72 27 Q97 8 136 7 L176 9 Q202 13 214 27 Z" fill="#1565c0" opacity="0.55"/>
    <!-- Rear window slanted -->
    <path d="M72 27 L68 40 Q60 36 55 27 Z" fill="#1565c0" opacity="0.45"/>
    <!-- Side window -->
    <path d="M135 27 L178 9 L215 27 L178 27 Z" fill="#1e3a8a" opacity="0.5"/>
    <!-- BMW kidney grille -->
    <rect x="215" y="40" width="7" height="9" rx="1" fill="#0d0d1a" stroke="#1565c0" stroke-width="1"/>
    <line x1="218" y1="40" x2="218" y2="49" stroke="#0d47a1" stroke-width="0.8"/>
    <!-- Front bumper aggressive -->
    <path d="M222 50 L234 50 Q238 53 238 60 L228 60 Z" fill="#0a0a1a" stroke="#1a237e" stroke-width="1"/>
    <!-- Front splitter -->
    <rect x="222" y="58" width="16" height="3" rx="1" fill="#1565c0"/>
    <!-- Headlight LED -->
    <polygon points="218,36 232,38 232,47 218,46" fill="#e3f2fd" stroke="#90caf9" stroke-width="0.8"/>
    <line x1="218" y1="36" x2="232" y2="38" stroke="#4fc3f7" stroke-width="2.5"/>
    <line x1="218" y1="39" x2="232" y2="41" stroke="rgba(79,195,247,0.4)" stroke-width="1"/>
    <!-- Headlight glow -->
    <ellipse cx="234" cy="42" rx="6" ry="4" fill="rgba(79,195,247,0.25)"/>
    <!-- Rear bumper -->
    <path d="M18 50 L6 50 Q2 53 2 60 L18 60 Z" fill="#0a0a1a" stroke="#1a237e" stroke-width="1"/>
    <!-- Tail light strip -->
    <rect x="4" y="40" width="14" height="6" rx="1" fill="#ef5350" stroke="#b71c1c" stroke-width="0.8"/>
    <rect x="6" y="41" width="10" height="4" rx="0.5" fill="#ff1744" opacity="0.8"/>
    <!-- M4 badge -->
    <rect x="6" y="30" width="16" height="8" rx="1.5" fill="#0d0d1a" stroke="#1565c0" stroke-width="0.8"/>
    <text x="14" y="37" font-size="5.5" font-family="Arial" font-weight="bold"
          fill="#4fc3f7" text-anchor="middle">M4</text>
    <!-- BMW roundel -->
    <circle cx="198" cy="13" r="6" fill="#fff" stroke="#1a237e" stroke-width="0.8"/>
    <path d="M198 7 A6 6 0 0 1 204 13 L198 13 Z" fill="#1565c0"/>
    <path d="M198 13 A6 6 0 0 1 192 13 L198 7 A6 6 0 0 1 198 13 Z" fill="#fff"/>
    <path d="M192 13 A6 6 0 0 1 198 19 L198 13 Z" fill="#1565c0"/>
    <path d="M198 13 A6 6 0 0 1 204 13 L198 19 A6 6 0 0 1 198 13 Z" fill="#fff"/>
    <!-- Door line -->
    <line x1="128" y1="14" x2="128" y2="58" stroke="#1a237e" stroke-width="0.8" opacity="0.6"/>
    <!-- Side vent -->
    <path d="M90 40 Q95 36 105 38 L103 44 Q93 44 90 40Z" fill="#0d0d1a" stroke="#1565c0" stroke-width="0.8"/>
    <!-- Door handle -->
    <rect x="150" y="38" width="12" height="2.5" rx="1" fill="#4fc3f7" opacity="0.7"/>
    <!-- Rear diffuser -->
    <rect x="2" y="55" width="18" height="6" rx="1" fill="#111" stroke="#1a237e" stroke-width="0.8"/>
    <line x1="7"  y1="55" x2="7"  y2="61" stroke="#1565c0" stroke-width="0.5"/>
    <line x1="12" y1="55" x2="12" y2="61" stroke="#1565c0" stroke-width="0.5"/>
    <line x1="17" y1="55" x2="17" y2="61" stroke="#1565c0" stroke-width="0.5"/>
    <!-- Exhaust tips -->
    <ellipse cx="8"  cy="61" rx="3" ry="2" fill="#222" stroke="#555" stroke-width="0.8"/>
    <ellipse cx="15" cy="61" rx="3" ry="2" fill="#222" stroke="#555" stroke-width="0.8"/>
    <!-- Front wheel -->
    <circle cx="178" cy="68" r="16" fill="#0a0a14" stroke="#1565c0" stroke-width="2"/>
    <circle cx="178" cy="68" r="11" fill="#111" stroke="#1a237e" stroke-width="1"/>
    <circle class="wheel-spin" cx="178" cy="68" r="8" fill="none" stroke="#1565c0" stroke-width="1"
            stroke-dasharray="4 4"/>
    <line class="wheel-spin" x1="170" y1="68" x2="186" y2="68" stroke="#4fc3f7" stroke-width="1.2"/>
    <line class="wheel-spin" x1="178" y1="60" x2="178" y2="76" stroke="#4fc3f7" stroke-width="1.2"/>
    <circle cx="178" cy="68" r="3.5" fill="#4fc3f7"/>
    <!-- Rear wheel -->
    <circle cx="55" cy="68" r="16" fill="#0a0a14" stroke="#1565c0" stroke-width="2"/>
    <circle cx="55" cy="68" r="11" fill="#111" stroke="#1a237e" stroke-width="1"/>
    <circle class="wheel-spin" cx="55" cy="68" r="8" fill="none" stroke="#1565c0" stroke-width="1"
            stroke-dasharray="4 4"/>
    <line class="wheel-spin" x1="47" y1="68" x2="63" y2="68" stroke="#4fc3f7" stroke-width="1.2"/>
    <line class="wheel-spin" x1="55" y1="60" x2="55" y2="76" stroke="#4fc3f7" stroke-width="1.2"/>
    <circle cx="55" cy="68" r="3.5" fill="#4fc3f7"/>
    <!-- Brake caliper -->
    <rect x="167" y="62" width="6" height="4" rx="1" fill="#ef5350"/>
    <rect x="44"  y="62" width="6" height="4" rx="1" fill="#ef5350"/>
  </svg>

  <!-- Kawasaki GT650 / Ninja 650 style -->
  <svg class="gt650-bike" viewBox="0 0 175 90" xmlns="http://www.w3.org/2000/svg">
    <!-- Shadow -->
    <ellipse cx="87" cy="86" rx="62" ry="5" fill="#000" opacity="0.45"/>
    <!-- Frame -->
    <line x1="48"  y1="55" x2="125" y2="53" stroke="#1b5e20" stroke-width="3.5"/>
    <line x1="70"  y1="24" x2="70"  y2="55" stroke="#1b5e20" stroke-width="3"/>
    <line x1="70"  y1="24" x2="118" y2="53" stroke="#1b5e20" stroke-width="2.5"/>
    <line x1="70"  y1="38" x2="95"  y2="28" stroke="#2e7d32" stroke-width="2"/>
    <!-- Full fairing front -->
    <path d="M38 24 Q35 14 48 10 L66 12 L68 32 L50 36 Z"
          fill="#1b5e20" stroke="#111" stroke-width="1.2"/>
    <!-- Fairing side -->
    <path d="M66 12 Q82 6 100 10 L116 20 L108 40 L68 38 Z"
          fill="#2e7d32" stroke="#111" stroke-width="1.2"/>
    <!-- Green highlight stripe -->
    <path d="M68 12 Q86 7 102 11 L110 16 L105 20 Q88 14 70 16 Z"
          fill="#4caf50" opacity="0.5"/>
    <!-- Tank -->
    <path d="M78 14 Q100 6 122 12 L130 30 L118 38 L80 36 L70 24 Z"
          fill="#1b5e20" stroke="#111" stroke-width="1.2"/>
    <!-- Tank highlight -->
    <path d="M82 14 Q104 8 120 14 L124 20 L118 22 Q100 14 82 18 Z"
          fill="#4caf50" opacity="0.4"/>
    <!-- Seat -->
    <path d="M82 36 L132 32 L134 40 L82 44 Z" fill="#111" stroke="#000" stroke-width="1"/>
    <!-- Rear fairing -->
    <path d="M126 32 Q140 30 146 38 L140 44 Q130 42 126 40 Z"
          fill="#1b5e20" stroke="#111" stroke-width="1"/>
    <!-- Windscreen -->
    <path d="M40 22 Q40 12 50 10 L62 12 L58 24 Z"
          fill="#81c784" opacity="0.45" stroke="#aaa" stroke-width="0.8"/>
    <!-- Front fork -->
    <line x1="44" y1="24" x2="32" y2="60" stroke="#bbb" stroke-width="3.5"/>
    <line x1="48" y1="24" x2="36" y2="60" stroke="#999" stroke-width="2.5"/>
    <!-- Handlebar -->
    <path d="M40 22 Q52 14 70 20" stroke="#555" stroke-width="2.5" fill="none" stroke-linecap="round"/>
    <!-- Headlight -->
    <path d="M32 24 Q28 16 38 12 L50 14 L46 28 Z"
          fill="#fffde7" stroke="#ccc" stroke-width="1"/>
    <line x1="32" y1="24" x2="50" y2="14" stroke="#69f0ae" stroke-width="2.5"/>
    <!-- Headlight glow -->
    <ellipse cx="30" cy="22" rx="8" ry="5" fill="rgba(105,240,174,0.2)"/>
    <!-- Kawasaki badge -->
    <rect x="88" y="20" width="22" height="9" rx="1.5" fill="#1b5e20" stroke="#4caf50" stroke-width="0.8"/>
    <text x="99" y="27" font-size="5" font-family="Arial" font-weight="bold"
          fill="#69f0ae" text-anchor="middle">GT650</text>
    <!-- Tail light -->
    <path d="M140" y1="34" x2="152" y2="32 L154 40 L142 42" fill="#ef5350" stroke="#b71c1c"/>
    <polygon points="140,34 152,32 154,40 142,42" fill="#ef5350" stroke="#b71c1c" stroke-width="0.8"/>
    <!-- Engine -->
    <rect x="72" y="44" width="30" height="16" rx="2.5" fill="#1a1a1a" stroke="#2e7d32" stroke-width="1"/>
    <rect x="76" y="47" width="8"  height="8"  rx="1" fill="#222"/>
    <rect x="88" y="47" width="8"  height="8"  rx="1" fill="#222"/>
    <!-- Exhaust twin -->
    <path d="M102 56 Q118 58 132 52" stroke="#888" stroke-width="3.5" fill="none" stroke-linecap="round"/>
    <path d="M102 60 Q120 63 134 56" stroke="#777" stroke-width="3" fill="none" stroke-linecap="round"/>
    <!-- Exhaust glow -->
    <ellipse cx="134" cy="54" rx="5" ry="3" fill="rgba(255,140,0,0.25)"/>
    <!-- Front wheel -->
    <circle cx="34"  cy="68" r="18" fill="none" stroke="#4caf50" stroke-width="2.5"/>
    <circle cx="34"  cy="68" r="12" fill="#0a0f0a"/>
    <circle class="wheel-spin" cx="34" cy="68" r="8" fill="none"
            stroke="#4caf50" stroke-width="1" stroke-dasharray="5 5"/>
    <line class="wheel-spin" x1="26" y1="68" x2="42" y2="68" stroke="#69f0ae" stroke-width="1.2"/>
    <line class="wheel-spin" x1="34" y1="60" x2="34" y2="76" stroke="#69f0ae" stroke-width="1.2"/>
    <circle cx="34"  cy="68" r="4" fill="#69f0ae"/>
    <!-- Rear wheel -->
    <circle cx="124" cy="68" r="18" fill="none" stroke="#4caf50" stroke-width="2.5"/>
    <circle cx="124" cy="68" r="12" fill="#0a0f0a"/>
    <circle class="wheel-spin" cx="124" cy="68" r="8" fill="none"
            stroke="#4caf50" stroke-width="1" stroke-dasharray="5 5"/>
    <line class="wheel-spin" x1="116" y1="68" x2="132" y2="68" stroke="#69f0ae" stroke-width="1.2"/>
    <line class="wheel-spin" x1="124" y1="60" x2="124" y2="76" stroke="#69f0ae" stroke-width="1.2"/>
    <circle cx="124" cy="68" r="4" fill="#69f0ae"/>
    <!-- Swing arm -->
    <line x1="92" y1="60" x2="124" y2="64" stroke="#2e7d32" stroke-width="2.5"/>
    <!-- Brake caliper -->
    <rect x="126" y="63" width="5" height="4" rx="1" fill="#ef5350"/>
    <rect x="36"  y="63" width="5" height="4" rx="1" fill="#ef5350"/>
  </svg>
</div>
<div style="display:flex;justify-content:flex-end;margin:-18px 4px 16px;font-size:11px;color:#555566;letter-spacing:.06em">
    BMW M4 &nbsp;·&nbsp; KAWASAKI GT650
</div>
""", unsafe_allow_html=True)

    rpt = mgr.fleet_report()
    c1,c2,c3,c4,c5 = st.columns(5)
    for col,num,label,icon in [
        (c1,rpt["total"],"Total Vehicles","🚗"),
        (c2,rpt["available"],"Available","🟢"),
        (c3,rpt["rented"],"On Rent","🔴"),
        (c4,rpt["cars"],"Cars","🚘"),
        (c5,rpt["bikes"],"Bikes","🏍️"),
    ]:
        col.markdown(f"""<div class="stat-box">
            <div style="font-size:22px">{icon}</div>
            <div class="stat-number">{num}</div>
            <div class="stat-label">{label}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    ca,cb = st.columns(2)
    with ca:
        st.markdown("### 📋 Active Bookings")
        active = mgr.active_bookings()
        if not active: st.info("No active bookings right now.")
        for b in active[-5:]:
            od = (date.today()-b.end_date).days if date.today()>b.end_date else 0
            odb = f'<span class="badge badge-rented">⚠ {od}d overdue</span>' if od else ""
            st.markdown(f"""<div class="vehicle-card">
                <div class="card-header">#{b.booking_id} — {b.customer_name}</div>
                <div style="color:#8b8b9e;font-size:13px;">
                    {b.vehicle.brand} {b.vehicle.model} · {b.start_date} → {b.end_date} ·
                    <strong style="color:#ff8c00">{fmt_inr(b.total_cost())}</strong> {odb}
                </div></div>""", unsafe_allow_html=True)
    with cb:
        st.markdown("### ✅ Recent Returns")
        done = mgr.completed_bookings()[-5:]
        if not done: st.info("No completed bookings yet.")
        for b in reversed(done):
            st.markdown(f"""<div class="vehicle-card">
                <div class="card-header">#{b.booking_id} — {b.customer_name}</div>
                <div style="color:#8b8b9e;font-size:13px;">
                    {b.vehicle.brand} {b.vehicle.model} · Returned {b.actual_return_date} ·
                    <strong style="color:#4ade80">{fmt_inr(b.final_cost())}</strong>
                </div></div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: Fleet
# ══════════════════════════════════════════════════════════════════════════════
elif "Fleet" in page:
    st.markdown('<div class="page-title">🚘 Vehicle Fleet</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">All vehicles with live availability</div>', unsafe_allow_html=True)

    f1,f2,f3 = st.columns(3)
    with f1: vtype = st.selectbox("Type",["All","Car","Bike"])
    with f2: avail = st.selectbox("Status",["All","Available","Rented"])
    with f3: fuel_filter = st.selectbox("Fuel (Cars)",["All","Petrol","Diesel","Electric","CNG"])

    fleet = mgr.fleet
    if vtype!="All":       fleet=[v for v in fleet if v.vehicle_type()==vtype]
    if avail=="Available": fleet=[v for v in fleet if v.is_available]
    elif avail=="Rented":  fleet=[v for v in fleet if not v.is_available]
    if fuel_filter!="All": fleet=[v for v in fleet if isinstance(v,Car) and v.fuel_type==fuel_filter]

    st.markdown(f"**{len(fleet)} vehicles** matching filters"); st.markdown("---")
    cols = st.columns(2)
    for idx,v in enumerate(fleet):
        col = cols[idx%2]; is_car = isinstance(v,Car)
        ab = '<span class="badge badge-available">● Available</span>' if v.is_available else '<span class="badge badge-rented">● Rented</span>'
        tb = '<span class="badge badge-car">🚗 Car</span>' if is_car else '<span class="badge badge-bike">🏍️ Bike</span>'
        if is_car:
            fb = '<span class="badge badge-electric">⚡ EV</span>' if v.fuel_type=="Electric" else ""
            detail=f"{v.fuel_type} &nbsp;·&nbsp; {'AC' if v.has_ac else 'No AC'} &nbsp;·&nbsp; {v.seat_count} seats"
            extra=f"AC surcharge: ₹{v.ac_surcharge_per_day:,.0f}/day" if v.has_ac else "No AC surcharge"
        else:
            fb=""; detail=f"{v.engine_cc}cc &nbsp;·&nbsp; {v.bike_type}"; extra=f"{v.weekly_discount_pct}% off 7+ days"
        img = vehicle_img_html(v.vehicle_id,is_car,width="100%",height="130px",opacity=1.0 if v.is_available else .35)
        with col:
            st.markdown(f"""
<div class="card3d-wrap">
  <div class="card3d">
    <div class="card3d-edge"></div>
    <div class="card3d-bot-edge"></div>
    <div class="card3d-img">{img}</div>
    <div class="card3d-body">
      <div style="display:flex;justify-content:space-between;align-items:flex-start;">
        <div style="flex:1">
          <div class="card3d-name">{v.brand} {v.model}
            <span style="color:#555577;font-size:13px;font-weight:400"> {v.year}</span>
          </div>
          <div style="margin:4px 0 8px">{ab}{tb}{fb}</div>
          <div class="card3d-meta">
            {detail}<br>
            <span style="color:#666680">{extra} &nbsp;·&nbsp; ID: {v.vehicle_id}</span>
          </div>
        </div>
        <div style="text-align:right;padding-left:14px;flex-shrink:0">
          <div class="card3d-price">{fmt_inr(v.rate_per_day)}</div>
          <div style="color:#666680;font-size:11px;margin-top:2px">per day</div>
        </div>
      </div>
    </div>
  </div>
</div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: Book a Vehicle
# ══════════════════════════════════════════════════════════════════════════════
elif "Book" in page:
    st.markdown('<div class="page-title">📋 Book a Vehicle</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Select a vehicle and set your rental period</div>', unsafe_allow_html=True)

    if st.session_state.last_booking:
        b = st.session_state.last_booking
        st.markdown(f"""<div class="success-banner">
            ✅ Booking Confirmed! &nbsp; #{b.booking_id} &nbsp;·&nbsp;
            {b.vehicle.brand} {b.vehicle.model} &nbsp;·&nbsp;
            {b.duration_days()} days &nbsp;·&nbsp; {fmt_inr(b.total_cost())}
        </div>""", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        d1,d2 = st.columns(2)
        with d1:
            st.download_button("📥 Download Invoice (PDF)",
                data=generate_invoice_pdf(b),
                file_name=f"NandhaRentals_Invoice_{b.booking_id}.pdf",
                mime="application/pdf", use_container_width=True)
        with d2:
            st.download_button("📓 Download Bookings Notepad (.txt)",
                data=read_notepad().encode("utf-8"),
                file_name="NandhaRentals_Bookings.txt",
                mime="text/plain", use_container_width=True)
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Book another vehicle"):
            st.session_state.last_booking = None; st.rerun()

    cl,cr = st.columns(2)
    with cl:
        st.markdown("#### Customer Details")
        cname  = st.text_input("Customer Name", placeholder="Nandha Kumar")
        cphone = st.text_input("Phone Number",  placeholder="+91 98765 43210")
        st.markdown("#### Rental Period")
        td = date.today()
        start_date = st.date_input("Start Date", value=td, min_value=td)
        end_date   = st.date_input("End Date",   value=td+timedelta(days=3), min_value=td+timedelta(days=1))
        days = max(1,(end_date-start_date).days)
        st.markdown(f"**Duration:** {days} day{'s' if days!=1 else ''}")

    with cr:
        st.markdown("#### Select Vehicle")
        vtype = st.selectbox("Vehicle Type",["All","Car","Bike"])
        avail = mgr.available_vehicles(vtype if vtype!="All" else "All")
        if not avail:
            st.warning("No vehicles available.")
        else:
            opts = {f"{v.brand} {v.model} ({v.vehicle_id}) — {fmt_inr(v.rate_per_day)}/day":v for v in avail}
            lbl  = st.selectbox("Choose Vehicle",list(opts.keys()))
            cho  = opts[lbl]; ic = isinstance(cho,Car)
            st.markdown(f"""
<div class="card3d-wrap" style="margin:10px 0 4px 0">
  <div class="card3d">
    <div class="card3d-edge"></div><div class="card3d-bot-edge"></div>
    <div class="card3d-img">{vehicle_img_html(cho.vehicle_id,ic,width="100%",height="140px")}</div>
    <div class="card3d-body">
      <div class="card3d-name">{cho.brand} {cho.model}</div>
      <div class="card3d-meta">{'🚗 Car &nbsp;·&nbsp; '+cho.fuel_type+' &nbsp;·&nbsp; '+str(cho.seat_count)+' seats' if ic else '🏍️ Bike &nbsp;·&nbsp; '+str(cho.engine_cc)+'cc &nbsp;·&nbsp; '+cho.bike_type}</div>
    </div>
  </div>
</div>""", unsafe_allow_html=True)
            bd = cost_breakdown(cho,days)
            st.markdown("#### Estimated Cost")
            st.markdown('<div class="invoice-box">', unsafe_allow_html=True)
            rh=""
            for lx,amt in bd.items():
                if lx=="Total": continue
                col2="#f87171" if amt<0 else "#e8e6e0"
                rh+=f'<div class="invoice-row"><span>{lx}</span><span style="color:{col2}">{fmt_inr(abs(amt)) if amt<0 else fmt_inr(amt)}</span></div>'
            st.markdown(rh, unsafe_allow_html=True)
            st.markdown(f'<div class="invoice-total"><span>Total</span><span>{fmt_inr(bd["Total"])}</span></div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
            if isinstance(cho,Bike) and days>=7: st.success(f"🎉 {cho.weekly_discount_pct}% weekly discount applied!")
            if isinstance(cho,Car) and cho.has_ac: st.info(f"ℹ️ AC surcharge {fmt_inr(cho.ac_surcharge_per_day)}/day included.")
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Confirm Booking 🚀", use_container_width=True):
                if not cname.strip(): st.error("Please enter customer name.")
                elif end_date<=start_date: st.error("End date must be after start date.")
                else:
                    bk = mgr.rent_vehicle(cho.vehicle_id, cname.strip(), cphone.strip(), start_date, end_date)
                    if bk:
                        save_booking_to_notepad(bk)
                        blive.append_booking_event(bk)
                        blive.write_full_log(mgr.bookings)
                        st.session_state.last_booking = bk; st.rerun()
                    else:
                        st.error("Vehicle no longer available. Please refresh.")


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: Return Vehicle
# ══════════════════════════════════════════════════════════════════════════════
elif "Return" in page:
    st.markdown('<div class="page-title">↩️ Return Vehicle</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Process a return and generate final invoice</div>', unsafe_allow_html=True)

    if st.session_state.last_return:
        b=st.session_state.last_return; od=b.overdue_days()
        st.markdown(f"""<div class="success-banner">
            ✅ Vehicle Returned! #{b.booking_id} · Final Bill: {fmt_inr(b.final_cost())}
            {"· ⚠ "+str(od)+" day(s) overdue" if od else ""}
        </div>""", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        d1,d2 = st.columns(2)
        with d1:
            st.download_button("📥 Download Final Invoice (PDF)",
                data=generate_invoice_pdf(b,final_cost=b.final_cost(),actual_return=b.actual_return_date,overdue_days=od),
                file_name=f"NandhaRentals_FinalInvoice_{b.booking_id}.pdf",
                mime="application/pdf", use_container_width=True)
        with d2:
            st.download_button("📓 Download Bookings Notepad (.txt)",
                data=read_notepad().encode("utf-8"),
                file_name="NandhaRentals_Bookings.txt",
                mime="text/plain", use_container_width=True)
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Process another return"):
            st.session_state.last_return=None; st.rerun()

    active=mgr.active_bookings()
    if not active:
        st.info("No active bookings to return.")
    else:
        opts={f"#{b.booking_id} — {b.customer_name} — {b.vehicle.brand} {b.vehicle.model}":b for b in active}
        sb=opts[st.selectbox("Select Booking to Return",list(opts.keys()))]
        c1,c2=st.columns(2)
        with c1:
            st.markdown("#### Booking Details")
            ic=isinstance(sb.vehicle,Car)
            st.markdown(f"""
<div class="card3d-wrap" style="margin-bottom:12px">
  <div class="card3d">
    <div class="card3d-edge"></div><div class="card3d-bot-edge"></div>
    <div class="card3d-img" style="opacity:.75">{vehicle_img_html(sb.vehicle.vehicle_id,ic,width="100%",height="120px",opacity=1.0)}</div>
    <div class="card3d-body" style="padding:10px 16px 12px">
      <div class="card3d-name" style="font-size:17px">{sb.vehicle.brand} {sb.vehicle.model}</div>
      <div class="card3d-meta">{sb.vehicle.vehicle_id} &nbsp;·&nbsp; {sb.vehicle.year}</div>
    </div>
  </div>
</div>""", unsafe_allow_html=True)
            st.markdown(f"**Customer:** {sb.customer_name}")
            st.markdown(f"**Vehicle:** {sb.vehicle.brand} {sb.vehicle.model}")
            st.markdown(f"**Planned:** {sb.start_date} → {sb.end_date} ({sb.duration_days()} days)")
            st.markdown(f"**Planned Cost:** {fmt_inr(sb.total_cost())}")
        with c2:
            st.markdown("#### Return Details")
            ar = st.date_input("Actual Return Date",value=date.today(),min_value=sb.start_date)
            odd = max(0,(ar-sb.end_date).days)
            bc  = sb.total_cost()
            if odd>0:
                sc=sb.vehicle.rate_per_day*.2*odd; tot=round(bc+sc,2)
                st.warning(f"⚠ {odd} day(s) overdue — surcharge: {fmt_inr(sc)}")
            else: tot=bc
            st.markdown("#### Final Invoice Preview")
            st.markdown('<div class="invoice-box">', unsafe_allow_html=True)
            inv=f'<div class="invoice-row"><span>Base rental cost</span><span>{fmt_inr(bc)}</span></div>'
            if odd>0: inv+=f'<div class="invoice-row"><span>Late surcharge ({odd}d×20%)</span><span style="color:#f87171">{fmt_inr(tot-bc)}</span></div>'
            inv+=f'<div class="invoice-total"><span>Total Due</span><span>{fmt_inr(tot)}</span></div>'
            st.markdown(inv, unsafe_allow_html=True); st.markdown('</div>', unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Complete Return ✅",use_container_width=True):
                ret=mgr.process_return(sb.booking_id,ar)
                if ret:
                    save_return_to_notepad(ret)
                    blive.append_return_event(ret)
                    blive.write_full_log(mgr.bookings)
                    st.session_state.last_return=ret; st.rerun()
                else: st.error("Could not process return. Please try again.")


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: Booking History
# ══════════════════════════════════════════════════════════════════════════════
elif "History" in page:
    st.markdown('<div class="page-title">📜 Booking History</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">All bookings with downloadable invoices</div>', unsafe_allow_html=True)
    t1,t2,t3 = st.tabs(["Active","Completed","All Bookings"])

    def render_bks(bks):
        if not bks: st.info("No bookings to display."); return
        for b in reversed(bks):
            sc="#4ade80" if b.returned else "#ff8c00"
            st2=("Returned" if b.returned else "Active")
            od=b.overdue_days()
            odh=f'<span class="badge badge-rented">⚠ {od}d late</span>' if od else ""
            cost=b.final_cost() if b.returned else b.total_cost()
            ri=f"Returned: {b.actual_return_date}" if b.returned else f"Due: {b.end_date}"
            st.markdown(f"""<div class="vehicle-card">
                <div style="display:flex;justify-content:space-between;align-items:flex-start;">
                    <div>
                        <div class="card-header">#{b.booking_id}&nbsp;
                            <span style="font-size:13px;color:{sc};font-weight:500">{st2}</span>{odh}
                        </div>
                        <div style="color:#8b8b9e;font-size:13px;margin-bottom:4px">
                            👤 {b.customer_name} · 📞 {b.customer_phone or "N/A"}
                        </div>
                        <div style="color:#c9c6c0;font-size:13px;">
                            {b.vehicle.brand} {b.vehicle.model} · {b.start_date} → {b.end_date} · {b.duration_days()} days · {ri}
                        </div>
                    </div>
                    <div style="text-align:right;">
                        <div style="font-family:Rajdhani,sans-serif;font-size:20px;font-weight:700;color:#ff8c00">{fmt_inr(cost)}</div>
                        <div style="color:#8b8b9e;font-size:11px;">{"Final" if b.returned else "Estimated"}</div>
                    </div>
                </div></div>""", unsafe_allow_html=True)
            st.download_button(
                label="📥 Final Invoice" if b.returned else "📥 Booking Invoice",
                data=generate_invoice_pdf(b,final_cost=b.final_cost() if b.returned else None,
                                           actual_return=b.actual_return_date,overdue_days=b.overdue_days()),
                file_name=f"NandhaRentals_{b.booking_id}.pdf", mime="application/pdf",
                key=f"dl_{b.booking_id}")
            st.markdown("<br>", unsafe_allow_html=True)

    with t1: render_bks(mgr.active_bookings())
    with t2: render_bks(mgr.completed_bookings())
    with t3: render_bks(mgr.bookings)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: Add Vehicle
# ══════════════════════════════════════════════════════════════════════════════
elif "Add" in page:
    st.markdown('<div class="page-title">➕ Add Vehicle</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Expand the Nandha Rental fleet</div>', unsafe_allow_html=True)

    vtype = st.radio("Vehicle Type",["Car","Bike"],horizontal=True)
    c1,c2 = st.columns(2)
    with c1:
        vid=st.text_input("Vehicle ID",placeholder="C006 or B006")
        brand=st.text_input("Brand",placeholder="Toyota / Honda")
        model=st.text_input("Model",placeholder="Innova / CBR 300R")
        year=st.number_input("Year",min_value=2000,max_value=2026,value=2023)
        color=st.text_input("Color",placeholder="Midnight Black")
    with c2:
        rate=st.number_input("Rate per Day (₹)",min_value=100.0,value=1500.0,step=50.0)
        if vtype=="Car":
            seats=st.number_input("Seat Count",min_value=2,max_value=9,value=5)
            fuel=st.selectbox("Fuel Type",["Petrol","Diesel","Electric","CNG"])
            has_ac=st.checkbox("Has AC",value=True)
            ac_s=st.number_input("AC Surcharge/day (₹)",min_value=0.0,value=200.0,step=50.0,disabled=not has_ac)
        else:
            cc=st.number_input("Engine CC",min_value=50,max_value=2000,value=200)
            bt=st.selectbox("Bike Type",["Sport","Cruiser","Scooter","Adventure"])
            disc=st.number_input("Weekly Discount (%)",min_value=0.0,max_value=50.0,value=10.0,step=1.0)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Add to Fleet ➕",use_container_width=True):
        if not all([vid.strip(),brand.strip(),model.strip()]):
            st.error("Please fill in Vehicle ID, Brand, and Model.")
        else:
            v = (Car(vehicle_id=vid.strip(),brand=brand.strip(),model=model.strip(),
                     rate_per_day=rate,year=year,color=color or "White",
                     seat_count=seats,fuel_type=fuel,has_ac=has_ac,ac_surcharge_per_day=ac_s if has_ac else 0)
                 if vtype=="Car" else
                 Bike(vehicle_id=vid.strip(),brand=brand.strip(),model=model.strip(),
                      rate_per_day=rate,year=year,color=color or "White",
                      engine_cc=cc,bike_type=bt,weekly_discount_pct=disc))
            if mgr.add_vehicle(v):
                st.success(f"✅ {brand} {model} ({vid}) added to Nandha Rental fleet!")
                st.balloons()
            else:
                st.error(f"Vehicle ID '{vid}' already exists. Choose a unique ID.")
