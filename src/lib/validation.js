// وحّد الأرقام العربية والفارسية للتحقق من الصيغة دون تغيير قيمة الحقل.
const normalizeDigits = (value) =>
  value.replace(/[٠-٩۰-۹]/g, (digit) => {
    const code = digit.codePointAt(0);
    return String(code - (code >= 0x6f0 ? 0x6f0 : 0x660));
  });

// أعد معرف الرسالة المترجمة أو null؛ التحقق من الصيغة لا يثبت الهوية أو ملكية البريد.
export function validateField(key, control, serviceKeys) {
  const value = control.value.trim();
  if (key === 'name') {
    if (!value) return 'error.name.required';
    const length = Array.from(value).length;
    if (length < 2 || length > 100) return 'error.name.invalid';
  }
  if (key === 'phone') {
    if (!value) return 'error.phone.required';
    const normalized = normalizeDigits(value);
    const count = normalized.replace(/\D/g, '').length;
    if (!/^\+?[\d\s()-]+$/.test(normalized) || count < 7 || count > 15)
      return 'error.phone.invalid';
  }
  if (key === 'email' && value) {
    const validFormat = /^[^\s@]+@[^\s@.]+(?:\.[^\s@.]+)+$/.test(value);
    if (value.length > 254 || !validFormat) return 'error.email.invalid';
  }
  if (key === 'service' && !serviceKeys.has(value))
    return 'error.service.required';
  if (key === 'summary' && Array.from(control.value).length > 600)
    return 'error.summary.long';
  if (key === 'consent' && !control.checked) return 'error.consent.required';
  return null;
}
