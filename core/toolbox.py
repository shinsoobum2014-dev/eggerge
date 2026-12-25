"""UAI built-in toolbox: safe standard-library utilities.

Each tool accepts a JSON object. File mutation, network access, and shell execution
are intentionally excluded from this first toolbox release.
"""

import base64
import csv
import datetime as dt
import hashlib
import hmac
import json
import math
import os
import platform
import re
import statistics
import textwrap
import unicodedata
import uuid
from pathlib import Path
from urllib.parse import quote, unquote


def _text(args):
    return str(args.get("text", ""))


def _number(args, key="value"):
    value = args.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"'{key}' must be a number")
    return value


def _items(args):
    value = args.get("items", [])
    if not isinstance(value, list):
        raise ValueError("'items' must be a JSON array")
    return value


def _json_value(args):
    return args.get("value")


def _csv_parse(args):
    return list(csv.DictReader(_text(args).splitlines()))


def _slug(args):
    raw = unicodedata.normalize("NFKD", _text(args)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-zA-Z0-9]+", "-", raw).strip("-").lower()


def _is_prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, math.isqrt(n) + 1))


def _fibonacci(args):
    n = int(_number(args))
    if not 0 <= n <= 10000:
        raise ValueError("value must be between 0 and 10000")
    a, b = 0, 1
    out = []
    for _ in range(n):
        out.append(a)
        a, b = b, a + b
    return out


def _date_parse(args):
    return dt.date.fromisoformat(_text(args))


def _hash(algo):
    return lambda args: hashlib.new(algo, _text(args).encode("utf-8")).hexdigest()


def _path_info(args):
    p = Path(_text(args)).expanduser()
    return {"name": p.name, "suffix": p.suffix, "parent": str(p.parent),
            "absolute": str(p.absolute()), "exists": p.exists(),
            "is_file": p.is_file(), "is_dir": p.is_dir()}


def _safe_listdir(args):
    p = Path(_text(args) or ".").expanduser()
    if not p.exists() or not p.is_dir():
        raise ValueError("path must be an existing directory")
    return [{"name": x.name, "type": "directory" if x.is_dir() else "file"}
            for x in sorted(p.iterdir(), key=lambda x: x.name.lower())]


def _mean(args):
    return statistics.mean(_items(args))


def _median(args):
    return statistics.median(_items(args))


def _stdev(args):
    return statistics.stdev(_items(args))


def _percent(args):
    return _number(args, "part") / _number(args, "whole") * 100


def _clamp(args):
    return max(_number(args, "minimum"), min(_number(args, "value"), _number(args, "maximum")))


def _date_add(args):
    date = dt.date.fromisoformat(str(args["date"]))
    return (date + dt.timedelta(days=int(args.get("days", 0)))).isoformat()


def _date_diff(args):
    a = dt.date.fromisoformat(str(args["start"]))
    b = dt.date.fromisoformat(str(args["end"]))
    return (b - a).days


def _wrap(args):
    return textwrap.fill(_text(args), width=int(args.get("width", 80)))


def _csv_to_json(args):
    return _csv_parse(args)


def _json_to_csv(args):
    rows = _json_value(args)
    if not isinstance(rows, list) or not rows or not all(isinstance(r, dict) for r in rows):
        raise ValueError("value must be a non-empty array of JSON objects")
    import io
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()


def _system_info(_args):
    return {"platform": platform.platform(), "python": platform.python_version(),
            "architecture": platform.machine(), "processor": platform.processor(),
            "cwd": os.getcwd()}


def _url_encode(args):
    return quote(_text(args), safe="")


def _url_decode(args):
    return unquote(_text(args))


def _base64_encode(args):
    return base64.b64encode(_text(args).encode()).decode()


def _base64_decode(args):
    try:
        return base64.b64decode(_text(args), validate=True).decode("utf-8")
    except Exception as exc:
        raise ValueError(f"invalid base64 UTF-8 input: {exc}") from exc


def _json_format(args):
    value = _json_value(args)
    if isinstance(value, str):
        value = json.loads(value)
    return json.dumps(value, ensure_ascii=False, indent=int(args.get("indent", 2)))


def _json_valid(args):
    try:
        json.loads(_text(args))
        return True
    except json.JSONDecodeError:
        return False


def _text_replace(args):
    return _text(args).replace(str(args.get("old", "")), str(args.get("new", "")))


def _text_split(args):
    sep = args.get("separator")
    return _text(args).split(sep)


def _text_join(args):
    return str(args.get("separator", "")).join(str(x) for x in _items(args))


def _text_contains(args):
    return str(args.get("needle", "")) in _text(args)


def _text_count(args):
    return _text(args).count(str(args.get("needle", "")))


def _text_lines(args):
    return len(_text(args).splitlines())


def _text_words(args):
    return len(_text(args).split())


def _text_chars(args):
    return len(_text(args))


def _text_frequency(args):
    return {word: _text(args).lower().split().count(word)
            for word in sorted(set(_text(args).lower().split()))}


def _text_remove_digits(args):
    return re.sub(r"\d+", "", _text(args))


def _text_remove_punctuation(args):
    return "".join(ch for ch in _text(args) if not unicodedata.category(ch).startswith("P"))


def _text_title(args):
    return _text(args).title()


def _text_capitalize(args):
    return _text(args).capitalize()


def _text_reverse(args):
    return _text(args)[::-1]


def _text_trim(args):
    return _text(args).strip()


def _text_upper(args):
    return _text(args).upper()


def _text_lower(args):
    return _text(args).lower()


def _text_starts(args):
    return _text(args).startswith(str(args.get("prefix", "")))


def _text_ends(args):
    return _text(args).endswith(str(args.get("suffix", "")))


def _text_palindrome(args):
    cleaned = re.sub(r"[^a-z0-9]", "", _text(args).lower())
    return cleaned == cleaned[::-1]


def _math_factorial(args):
    n = int(_number(args))
    if n < 0 or n > 10000:
        raise ValueError("value must be between 0 and 10000")
    return math.factorial(n)


def _math_gcd(args):
    return math.gcd(*(int(x) for x in _items(args)))


def _math_lcm(args):
    return math.lcm(*(int(x) for x in _items(args)))


def _math_product(args):
    result = 1
    for value in _items(args):
        result *= value
    return result


def _math_sum(args):
    return sum(_items(args))


def _math_min(args):
    return min(_items(args))


def _math_max(args):
    return max(_items(args))


def _math_sqrt(args):
    return math.sqrt(_number(args))


def _math_log(args):
    return math.log(_number(args), float(args.get("base", math.e)))


def _math_power(args):
    return _number(args, "base") ** _number(args, "exponent")


def _math_divide(args):
    divisor = _number(args, "b")
    if divisor == 0:
        raise ValueError("division by zero")
    return _number(args, "a") / divisor


def _math_binary(op):
    return lambda a: op(_number(a, "a"), _number(a, "b"))


def _math_round(args):
    return round(_number(args), int(args.get("digits", 0)))


def _math_floor(args):
    return math.floor(_number(args))


def _math_ceil(args):
    return math.ceil(_number(args))


def _math_abs(args):
    return abs(_number(args))


def _math_is_prime(args):
    return _is_prime(int(_number(args)))


def _math_even(args):
    return int(_number(args)) % 2 == 0


def _math_odd(args):
    return int(_number(args)) % 2 != 0


def _math_percentage(args):
    return _number(args, "value") * _number(args, "percent") / 100


def _math_range(args):
    start, stop = int(args.get("start", 0)), int(args["stop"])
    step = int(args.get("step", 1))
    if step == 0 or abs(stop - start) > 100000:
        raise ValueError("invalid or excessively large range")
    return list(range(start, stop, step))


def _uuid(_args):
    return str(uuid.uuid4())


def _timestamp(_args):
    return dt.datetime.now(dt.timezone.utc).isoformat()


def _today(_args):
    return dt.date.today().isoformat()


def _now_local(_args):
    return dt.datetime.now().astimezone().isoformat()


def _iso_week(args):
    date = dt.date.fromisoformat(_text(args))
    return {"year": date.isocalendar().year, "week": date.isocalendar().week,
            "weekday": date.isocalendar().weekday}


def _json_keys(args):
    value = _json_value(args)
    if isinstance(value, str):
        value = json.loads(value)
    if not isinstance(value, dict):
        raise ValueError("value must be a JSON object")
    return list(value.keys())


def _json_values(args):
    value = _json_value(args)
    if isinstance(value, str):
        value = json.loads(value)
    if not isinstance(value, dict):
        raise ValueError("value must be a JSON object")
    return list(value.values())


def _json_type(args):
    value = _json_value(args)
    if isinstance(value, str):
        try:
            value = json.loads(value)
        except json.JSONDecodeError:
            return "string"
    if value is None: return "null"
    if isinstance(value, bool): return "boolean"
    if isinstance(value, (int, float)): return "number"
    if isinstance(value, list): return "array"
    if isinstance(value, dict): return "object"
    return "string"


def _json_compact(args):
    value = _json_value(args)
    if isinstance(value, str):
        value = json.loads(value)
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def _json_escape(args):
    return json.dumps(_text(args), ensure_ascii=False)


def _json_unescape(args):
    return json.loads(_text(args))


def _file_read(args):
    p = Path(_text(args)).expanduser().resolve()
    if not p.is_file() or p.stat().st_size > 1_000_000:
        raise ValueError("file must exist and be no larger than 1 MB")
    return p.read_text(encoding="utf-8")


def _file_size(args):
    p = Path(_text(args)).expanduser()
    if not p.is_file():
        raise ValueError("path must be an existing file")
    return p.stat().st_size


def _file_extension(args):
    return Path(_text(args)).suffix


def _file_lines(args):
    return len(_file_read(args).splitlines())


def _path_name(args):
    return Path(_text(args)).name


def _path_parent(args):
    return str(Path(_text(args)).parent)


def _path_suffix(args):
    return Path(_text(args)).suffix


def _path_stem(args):
    return Path(_text(args)).stem


def _path_exists(args):
    return Path(_text(args)).expanduser().exists()


def _path_isdir(args):
    return Path(_text(args)).expanduser().is_dir()


def _path_isfile(args):
    return Path(_text(args)).expanduser().is_file()


def _path_absolute(args):
    return str(Path(_text(args)).expanduser().absolute())


def _path_resolve(args):
    return str(Path(_text(args)).expanduser().resolve())


def _path_parts(args):
    return list(Path(_text(args)).parts)


def _path_list(args):
    return _safe_listdir(args)


def _hash_sha256(args):
    return _hash("sha256")(args)


def _hash_sha1(args):
    return _hash("sha1")(args)


def _hash_md5(args):
    return _hash("md5")(args)


def _hash_sha512(args):
    return _hash("sha512")(args)


def _hash_blake2b(args):
    return _hash("blake2b")(args)


def _hash_blake2s(args):
    return _hash("blake2s")(args)


def _hash_sha3_256(args):
    return _hash("sha3_256")(args)


def _hash_sha3_512(args):
    return _hash("sha3_512")(args)


def _hash_compare(args):
    return hmac.compare_digest(str(args.get("a", "")), str(args.get("b", "")))


def _csv_headers(args):
    rows = _csv_parse(args)
    return list(rows[0].keys()) if rows else []


def _csv_rows(args):
    return len(_csv_parse(args))


def _csv_filter(args):
    key, value = str(args["key"]), args.get("value")
    return [row for row in _csv_parse(args) if row.get(key) == str(value)]


def _csv_unique(args):
    key = str(args["key"])
    return sorted({row.get(key, "") for row in _csv_parse(args)})


def _url_parts(args):
    from urllib.parse import urlsplit
    p = urlsplit(_text(args))
    return {"scheme": p.scheme, "host": p.hostname, "port": p.port,
            "path": p.path, "query": p.query, "fragment": p.fragment}


def _url_query(args):
    from urllib.parse import parse_qs
    return parse_qs(str(args.get("query", "")))


def _url_build_query(args):
    from urllib.parse import urlencode
    values = _json_value(args)
    if not isinstance(values, dict):
        raise ValueError("value must be a JSON object")
    return urlencode(values, doseq=True)


def _regex_search(args):
    match = re.search(str(args["pattern"]), _text(args))
    return match.group(0) if match else None


def _regex_findall(args):
    return re.findall(str(args["pattern"]), _text(args))


def _regex_replace(args):
    return re.sub(str(args["pattern"]), str(args.get("replacement", "")), _text(args))


def _regex_match(args):
    return re.fullmatch(str(args["pattern"]), _text(args)) is not None


def _text_wrap(args):
    return _wrap(args)


def _text_dedent(args):
    return textwrap.dedent(_text(args))


def _text_indent(args):
    return textwrap.indent(_text(args), str(args.get("prefix", "    ")))


def _unicode_info(args):
    return [{"character": c, "codepoint": f"U+{ord(c):04X}",
             "name": unicodedata.name(c, "UNKNOWN")}
            for c in _text(args)]


def _unicode_normalize(args):
    form = str(args.get("form", "NFC"))
    if form not in {"NFC", "NFD", "NFKC", "NFKD"}:
        raise ValueError("form must be NFC, NFD, NFKC, or NFKD")
    return unicodedata.normalize(form, _text(args))


def _stats_summary(args):
    values = _items(args)
    return {"count": len(values), "sum": sum(values), "min": min(values),
            "max": max(values), "mean": statistics.mean(values),
            "median": statistics.median(values)}


# Registry deliberately contains safe, deterministic local operations only.
_TOOL_HANDLERS = {
    "text.upper": _text_upper, "text.lower": _text_lower,
    "text.title": _text_title, "text.capitalize": _text_capitalize,
    "text.reverse": _text_reverse, "text.trim": _text_trim,
    "text.count": _text_count, "text.contains": _text_contains,
    "text.split": _text_split, "text.join": _text_join,
    "text.replace": _text_replace, "text.lines": _text_lines,
    "text.words": _text_words, "text.characters": _text_chars,
    "text.frequency": _text_frequency, "text.slug": _slug,
    "text.remove_digits": _text_remove_digits,
    "text.remove_punctuation": _text_remove_punctuation,
    "text.starts_with": _text_starts, "text.ends_with": _text_ends,
    "text.palindrome": _text_palindrome, "text.wrap": _text_wrap,
    "text.dedent": _text_dedent, "text.indent": _text_indent,
    "text.unicode_info": _unicode_info, "text.normalize_unicode": _unicode_normalize,
    "math.add": _math_binary(lambda a, b: a + b),
    "math.subtract": _math_binary(lambda a, b: a - b),
    "math.multiply": _math_binary(lambda a, b: a * b),
    "math.divide": _math_divide, "math.power": _math_power,
    "math.sqrt": _math_sqrt, "math.log": _math_log,
    "math.absolute": _math_abs, "math.round": _math_round,
    "math.floor": _math_floor, "math.ceil": _math_ceil,
    "math.minimum": _math_min, "math.maximum": _math_max,
    "math.sum": _math_sum, "math.product": _math_product,
    "math.mean": _mean, "math.median": _median, "math.stdev": _stdev,
    "math.gcd": _math_gcd, "math.lcm": _math_lcm,
    "math.factorial": _math_factorial, "math.fibonacci": _fibonacci,
    "math.is_prime": _math_is_prime, "math.is_even": _math_even,
    "math.is_odd": _math_odd, "math.percentage": _math_percentage,
    "math.percent_of": _percent, "math.clamp": _clamp,
    "math.range": _math_range, "math.statistics": _stats_summary,
    "json.format": _json_format, "json.valid": _json_valid,
    "json.keys": _json_keys, "json.values": _json_values,
    "json.type": _json_type, "json.compact": _json_compact,
    "json.escape": _json_escape, "json.unescape": _json_unescape,
    "csv.parse": _csv_parse, "csv.to_json": _csv_to_json,
    "csv.to_text": _json_to_csv, "csv.headers": _csv_headers,
    "csv.row_count": _csv_rows, "csv.filter": _csv_filter,
    "csv.unique_values": _csv_unique,
    "date.today": _today, "date.now_utc": _timestamp,
    "date.now_local": _now_local, "date.add_days": _date_add,
    "date.difference_days": _date_diff, "date.iso_week": _iso_week,
    "date.validate": lambda a: _date_parse(a).isoformat(),
    "encoding.base64_encode": _base64_encode,
    "encoding.base64_decode": _base64_decode,
    "encoding.url_encode": _url_encode, "encoding.url_decode": _url_decode,
    "url.parts": _url_parts, "url.parse_query": _url_query,
    "url.build_query": _url_build_query,
    "hash.sha256": _hash_sha256, "hash.sha1": _hash_sha1,
    "hash.md5": _hash_md5, "hash.sha512": _hash_sha512,
    "hash.blake2b": _hash_blake2b, "hash.blake2s": _hash_blake2s,
    "hash.sha3_256": _hash_sha3_256, "hash.sha3_512": _hash_sha3_512,
    "hash.compare": _hash_compare,
    "file.read_text": _file_read, "file.size": _file_size,
    "file.extension": _file_extension, "file.line_count": _file_lines,
    "path.info": _path_info, "path.name": _path_name,
    "path.parent": _path_parent, "path.suffix": _path_suffix,
    "path.stem": _path_stem, "path.exists": _path_exists,
    "path.is_directory": _path_isdir, "path.is_file": _path_isfile,
    "path.absolute": _path_absolute, "path.resolve": _path_resolve,
    "path.parts": _path_parts, "path.list_directory": _path_list,
    "system.info": _system_info, "system.uuid": _uuid,
    "regex.search": _regex_search, "regex.findall": _regex_findall,
    "regex.replace": _regex_replace, "regex.full_match": _regex_match,
}

TOOL_DESCRIPTIONS = {
    name: f"Safe local {name.replace('.', ' ')} utility"
    for name in _TOOL_HANDLERS
}


def list_tools(category: str | None = None) -> list[dict[str, str]]:
    """Return all built-in tools, optionally filtered by category."""
    names = sorted(_TOOL_HANDLERS)
    if category:
        names = [name for name in names if name.startswith(category.lower() + ".")]
    return [{"name": name, "category": name.split(".", 1)[0],
             "description": TOOL_DESCRIPTIONS[name]} for name in names]


def run_tool(name: str, arguments: dict):
    """Run one named built-in tool with a JSON-compatible argument object."""
    if name not in _TOOL_HANDLERS:
        raise ValueError(f"Unknown tool '{name}'. Use 'tools' to list available tools.")
    if not isinstance(arguments, dict):
        raise ValueError("Tool arguments must be a JSON object.")
    return _TOOL_HANDLERS[name](arguments)


def tool_count() -> int:
    return len(_TOOL_HANDLERS)
