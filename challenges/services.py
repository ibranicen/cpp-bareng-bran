import os
import requests


def run_cpp_code(source_code, stdin_data=""):
    """
    Menjalankan kode C++ secara aman di sandbox eksternal.
    Mengembalikan dict: {'ok': bool, 'output': str, 'error': str}
    """
    # 1. Coba lewat Judge0 CE (bisa pakai API key RapidAPI di .env nanti jika perlu)
    judge0_url = os.getenv(
        "JUDGE0_API_URL",
        "https://ce.judge0.com/submissions?base64_encoded=false&wait=true",
    )
    headers = {"Content-Type": "application/json"}
    api_key = os.getenv("CODE_API_KEY")
    api_host = os.getenv("JUDGE0_API_HOST")
    if api_key and api_host:
        headers["X-RapidAPI-Key"] = api_key
        headers["X-RapidAPI-Host"] = api_host

    try:
        resp = requests.post(
            judge0_url,
            json={
                "source_code": source_code,
                "language_id": 54,  # C++ (GCC 9.2.0)
                "stdin": stdin_data,
            },
            headers=headers,
            timeout=15,
        )
        if resp.status_code in (200, 201):
            data = resp.json()
            compile_err = data.get("compile_output")
            stderr = data.get("stderr")
            stdout = data.get("stdout") or ""
            status_id = data.get("status", {}).get("id")

            if compile_err:
                return {"ok": False, "output": "", "error": f"Compile Error:\n{compile_err}"}
            if stderr:
                return {"ok": False, "output": stdout, "error": f"Runtime Error:\n{stderr}"}
            if status_id and status_id != 3:
                desc = data.get("status", {}).get("description", "Error")
                return {"ok": False, "output": stdout, "error": f"Eksekusi gagal: {desc}"}

            return {"ok": True, "output": stdout, "error": ""}
    except requests.RequestException:
        pass  # Lanjut ke cadangan (Wandbox)

    # 2. Cadangan otomatis: Wandbox API (gratis, tanpa API key)
    try:
        resp = requests.post(
            "https://wandbox.org/api/compile.json",
            json={
                "code": source_code,
                "compiler": "gcc-head",
                "stdin": stdin_data,
            },
            timeout=20,
        )
        if resp.status_code == 200:
            data = resp.json()
            compiler_err = data.get("compiler_error") or data.get("compiler_message")
            program_err = data.get("program_error")
            stdout = data.get("program_output") or ""
            status = str(data.get("status", "1"))

            if status != "0":
                err_msg = compiler_err or program_err or "Program berhenti dengan error."
                return {"ok": False, "output": stdout, "error": err_msg.strip()}

            return {"ok": True, "output": stdout, "error": ""}
    except requests.RequestException as exc:
        return {
            "ok": False,
            "output": "",
            "error": f"Gagal terhubung ke server compiler C++. Cek koneksi internetmu. ({exc})",
        }

    return {
        "ok": False,
        "output": "",
        "error": "Server compiler sedang sibuk. Coba klik Jalankan sekali lagi.",
    }


def normalize_output(text):
    """Rapikan spasi berlebih dan baris baru agar perbandingan output adil untuk pemula."""
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").strip().split("\n")]
    return "\n".join(lines)


def evaluate_challenge(challenge, source_code):
    """
    Menguji kode user terhadap seluruh TestCase milik challenge.
    """
    test_cases = challenge.test_cases.all()
    results = []
    all_passed = True
    logs = []

    for idx, tc in enumerate(test_cases, start=1):
        exec_res = run_cpp_code(source_code, tc.input_data)

        if not exec_res["ok"]:
            all_passed = False
            results.append({
                "case_number": idx,
                "passed": False,
                "is_hidden": tc.is_hidden,
                "input": "(Disembunyikan)" if tc.is_hidden else tc.input_data,
                "expected": "(Disembunyikan)" if tc.is_hidden else tc.expected_output.strip(),
                "actual": "",
                "error": exec_res["error"],
            })
            logs.append(f"Test Case #{idx}: ERROR - {exec_res['error']}")
            # Kalau compile error, langsung hentikan pengecekan test case berikutnya
            if "Compile Error" in exec_res["error"] or "error:" in exec_res["error"]:
                break
            continue

        actual = normalize_output(exec_res["output"])
        expected = normalize_output(tc.expected_output)
        passed = actual == expected

        if not passed:
            all_passed = False

        results.append({
            "case_number": idx,
            "passed": passed,
            "is_hidden": tc.is_hidden,
            "input": "(Disembunyikan)" if tc.is_hidden else tc.input_data,
            "expected": "(Disembunyikan)" if tc.is_hidden else expected,
            "actual": "(Disembunyikan)" if tc.is_hidden else actual,
            "error": "",
        })
        logs.append(f"Test Case #{idx}: {'LULUS' if passed else 'GAGAL'}")

    return {
        "all_passed": all_passed and len(results) > 0,
        "results": results,
        "output_log": "\n".join(logs),
    }