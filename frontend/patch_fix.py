from pathlib import Path
import re

root = Path('frontend/src')
for path in root.rglob('*.vue'):
    text = path.read_text(encoding='utf-8')
    original = text
    # fix extra closing parens introduced during patch
    text = re.sub(r"(api\.(?:get|post|put|delete)\([^\)\n]*?)\)\);", r"\1);", text)
    # fix wrong object parameter placement after api call
    text = text.replace("api.get('/api/admin/dashboard'), {", "api.get('/api/admin/dashboard', {")
    text = text.replace("api.post('/api/chatbot'), {", "api.post('/api/chatbot', {")
    text = text.replace("api.get(`/api/admin/search?type=company&q=${searchQuery.value}`));", "api.get(`/api/admin/search?type=company&q=${searchQuery.value}`);")
    text = text.replace("api.get(`/api/admin/search?type=student&q=${searchQuery.value}`));", "api.get(`/api/admin/search?type=student&q=${searchQuery.value}`);")
    text = text.replace("api.get(`/api/company/dashboard/${companyId}`));", "api.get(`/api/company/dashboard/${companyId}`);")
    text = text.replace("api.get(`/api/student/profile/${studentId}`));", "api.get(`/api/student/profile/${studentId}`);")
    if text != original:
        path.write_text(text, encoding='utf-8')
        print('fixed', path)
