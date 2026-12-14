import { useState } from "react"
import { addPropertyControls, ControlType } from "framer"

// Arketa "New Client Offers" intake form (lead source: introoffer).
// Same request the hosted form makes, and the same one lp.oakcliffpilates.com/newleadform sends.
// Arketa doesn't document this endpoint, so failures fall back to a link to the hosted form.
const FORM_ID = "1nyC2xRredbNALgaeru9"
const PARTNER_ID = "HiHvvbKZTDTGB69mbyWp5hX3PkL2"
const SUBMIT_URL = `https://apiv2-tkaeguucxq-uc.a.run.app/mass_campaigns_public/submit/${FORM_ID}`
const HOSTED_FORM = `https://app.arketa.co/oakcliffpilates/intake-form/${FORM_ID}`
const FIELD_TYPES = {
    _clientPhone: "client-phone",
    _marketingOptIn: "marketing-opt-in",
    _marketingOptInSms: "marketing-opt-in-sms",
}

const C = { black: "#0B0B0B", cream: "#F4EFE6", gold: "#C9A24A", goldWarm: "#E9C977", goldDeep: "#6E5320", error: "#FF8A80", errorLight: "#B3261E" }
const display = "'Khand', 'Arial Narrow', Impact, sans-serif"
const body = "'Montserrat', Arial, sans-serif"

const digits = (v: string) => {
    const d = v.replace(/\D/g, "")
    return d.length === 11 && d[0] === "1" ? d.slice(1) : d
}
const formatPhone = (v: string) => {
    const d = digits(v).slice(0, 10)
    if (d.length > 6) return `(${d.slice(0, 3)}) ${d.slice(3, 6)}-${d.slice(6)}`
    if (d.length > 3) return `(${d.slice(0, 3)}) ${d.slice(3)}`
    return d ? `(${d}` : ""
}
const uuid = () =>
    typeof crypto !== "undefined" && "randomUUID" in crypto
        ? crypto.randomUUID()
        : `${Date.now()}-${Math.random().toString(16).slice(2)}`

type Errors = Partial<Record<"firstName" | "lastName" | "email" | "phone", string>>

/**
 * @framerSupportedLayoutWidth any
 * @framerSupportedLayoutHeight auto
 */
export default function NewLeadForm(props) {
    const { theme, heading, buttonLabel, successTitle, successText, redirectUrl } = props
    const dark = theme === "dark"
    const fg = dark ? C.cream : C.black
    const sub = dark ? "rgba(244,239,230,.72)" : "rgba(11,11,11,.7)"
    const accent = dark ? C.gold : C.goldDeep
    const err = dark ? C.error : C.errorLight
    const fieldBg = dark ? "rgba(244,239,230,.06)" : "#fff"
    const fieldBd = dark ? "rgba(244,239,230,.22)" : "rgba(11,11,11,.22)"

    const [v, setV] = useState({ firstName: "", lastName: "", email: "", phone: "", company: "" })
    const [emailOptIn, setEmailOptIn] = useState(false)
    const [smsOptIn, setSmsOptIn] = useState(false)
    const [errors, setErrors] = useState<Errors>({})
    const [state, setState] = useState<"idle" | "sending" | "done" | "failed">("idle")

    const check = (k: keyof Errors, val: string) => {
        if (k === "firstName") return val.trim() ? "" : "Add your first name."
        if (k === "lastName") return val.trim() ? "" : "Add your last name."
        if (k === "email") return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(val.trim()) ? "" : "Add a valid email."
        return digits(val).length === 10 ? "" : "Add a 10-digit phone number."
    }

    const onSubmit = async (e) => {
        e.preventDefault()
        const next: Errors = {}
        ;(["firstName", "lastName", "email", "phone"] as const).forEach((k) => {
            const m = check(k, v[k])
            if (m) next[k] = m
        })
        setErrors(next)
        if (Object.keys(next).length) return
        if (v.company) return setState("done") // honeypot: bots get a quiet "success"

        setState("sending")
        try {
            const r = await fetch(SUBMIT_URL, {
                method: "POST",
                headers: { "Content-Type": "application/json", "partner-id": PARTNER_ID },
                body: JSON.stringify({
                    _first_name: v.firstName.trim(),
                    _last_name: v.lastName.trim(),
                    _email: v.email.trim().toLowerCase(),
                    _clientPhone: "+1" + digits(v.phone),
                    _marketingOptIn: emailOptIn,
                    _marketingOptInSms: smsOptIn,
                    fieldTypes: FIELD_TYPES,
                    requestId: uuid(),
                    submissionAttemptId: `${FORM_ID}-${Date.now()}`,
                }),
            })
            if (!r.ok) throw new Error(`HTTP ${r.status}`)
            setState("done")
            const w = window as any
            try { w.fbq?.("track", "Lead", { content_name: "New Client Offers" }) } catch {}
            try { w.gtag?.("event", "generate_lead", { form_name: "New Client Offers" }) } catch {}
            if (redirectUrl) setTimeout(() => (window.location.href = redirectUrl), 1600)
        } catch (error) {
            console.error("New lead form failed", error)
            try { (window as any).gtag?.("event", "lead_form_error", { form_name: "New Client Offers" }) } catch {}
            setState("failed")
        }
    }

    const label = { font: `600 11px/1.3 ${body}`, letterSpacing: ".14em", textTransform: "uppercase" as const, color: sub }
    const input = (bad?: string) => ({
        width: "100%", height: 48, padding: "0 14px", boxSizing: "border-box" as const,
        background: fieldBg, color: fg, border: `1px solid ${bad ? err : fieldBd}`, borderRadius: 2,
        font: `500 16px/1 ${body}`, outline: "none",
    })
    const field = (k: keyof Errors, text: string, type: string, auto: string, extra = {}) => (
        <label style={{ display: "grid", gap: 6 }}>
            <span style={label}>{text}</span>
            <input
                type={type} name={k} autoComplete={auto} value={v[k]} aria-invalid={!!errors[k]}
                onChange={(e) => {
                    const val = k === "phone" ? formatPhone(e.target.value) : e.target.value
                    setV({ ...v, [k]: val })
                    if (errors[k]) setErrors({ ...errors, [k]: check(k, val) })
                }}
                style={input(errors[k])} {...extra}
            />
            {errors[k] && <span style={{ font: `500 12px/1.35 ${body}`, color: err }}>{errors[k]}</span>}
        </label>
    )
    const box = (checked: boolean, set: (b: boolean) => void, text: string) => (
        <label style={{ display: "grid", gridTemplateColumns: "22px 1fr", gap: 10, alignItems: "start", cursor: "pointer", font: `400 13px/1.5 ${body}`, color: sub }}>
            <input type="checkbox" checked={checked} onChange={(e) => set(e.target.checked)} style={{ width: 18, height: 18, margin: "2px 0 0", accentColor: C.gold }} />
            <span>{text}</span>
        </label>
    )
    const goldButton = {
        background: dark ? C.gold : C.black, color: dark ? C.black : C.cream, border: 0, borderRadius: 2,
        font: `600 17px/1 ${display}`, letterSpacing: ".08em", textTransform: "uppercase" as const,
    }

    return (
        <div style={{ width: "100%", color: fg, fontFamily: body }}>
            {state === "done" ? (
                <div style={{ display: "grid", gap: 12 }}>
                    <div style={{ font: `600 11px/1.5 ${body}`, letterSpacing: ".3em", textTransform: "uppercase", color: accent }}>You're on the list</div>
                    <div style={{ font: `700 44px/.88 ${display}`, textTransform: "uppercase", letterSpacing: "-.015em" }}>{successTitle}</div>
                    <p style={{ margin: 0, font: `400 15px/1.6 ${body}`, color: sub }}>{successText}</p>
                    {redirectUrl && (
                        <a href={redirectUrl} style={{ ...goldButton, justifySelf: "start", display: "inline-block", padding: "17px 24px", textDecoration: "none" }}>
                            See intro offers
                        </a>
                    )}
                </div>
            ) : (
                <form onSubmit={onSubmit} noValidate style={{ display: "grid", gap: 14 }}>
                    {heading && <div style={{ font: `700 44px/.88 ${display}`, textTransform: "uppercase", letterSpacing: "-.015em" }}>{heading}</div>}
                    <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(160px, 1fr))", gap: 14 }}>
                        {field("firstName", "First name", "text", "given-name")}
                        {field("lastName", "Last name", "text", "family-name")}
                    </div>
                    {field("email", "Email", "email", "email", { inputMode: "email" })}
                    {field("phone", "Phone", "tel", "tel-national", { inputMode: "tel", placeholder: "(214) 555-0123" })}
                    {/* honeypot, hidden from people */}
                    <input name="company" tabIndex={-1} autoComplete="off" value={v.company}
                        onChange={(e) => setV({ ...v, company: e.target.value })}
                        style={{ position: "absolute", left: -9999, width: 1, height: 1, opacity: 0 }} aria-hidden="true" />
                    {box(emailOptIn, setEmailOptIn, "Yep, email me about classes, offers and OCP stuff.")}
                    {box(smsOptIn, setSmsOptIn, "You can text me too. Msg & data rates may apply. Reply STOP anytime.")}
                    {state === "failed" && (
                        <div style={{ padding: "12px 14px", border: `1px solid ${err}`, borderRadius: 2, font: `500 14px/1.5 ${body}` }}>
                            Something went wrong on our end. <a href={HOSTED_FORM} target="_blank" rel="noopener" style={{ color: fg }}>Use this form instead</a> and we'll get you in.
                        </div>
                    )}
                    <button type="submit" disabled={state === "sending"}
                        style={{ ...goldButton, height: 56, cursor: "pointer", opacity: state === "sending" ? 0.6 : 1 }}>
                        {state === "sending" ? "Sending…" : buttonLabel}
                    </button>
                    <p style={{ margin: 0, font: `400 11px/1.5 ${body}`, color: sub }}>By signing up you agree to hear from Oak Cliff Pilates. Unsubscribe anytime.</p>
                </form>
            )}
        </div>
    )
}

NewLeadForm.defaultProps = {
    theme: "dark",
    heading: "Exclusive intro offers",
    buttonLabel: "Get my intro offer",
    successTitle: "Alright! Let's get you in.",
    successText: "Now the fun part: pick your intro. Taking you there now.",
    redirectUrl: "https://www.oakcliffpilates.com/intro-offers",
}

addPropertyControls(NewLeadForm, {
    theme: { type: ControlType.Enum, options: ["dark", "light"], optionTitles: ["Dark", "Light"] },
    heading: { type: ControlType.String, placeholder: "Leave empty to hide" },
    buttonLabel: { type: ControlType.String },
    successTitle: { type: ControlType.String },
    successText: { type: ControlType.String, displayTextArea: true },
    redirectUrl: { type: ControlType.String, title: "Redirect after", placeholder: "optional URL" },
})
