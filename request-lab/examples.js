const templates = {
  "shellscript": {
    "label": "cURL · Bash",
    "body": "# Bash · cURL 7.55+\n(\n  set +x\n  set -eu\n  check() {\n    [[ \"$1\" =~ [^[:space:]] && \"$1\" != *$'\\r'* && \"$1\" != *$'\\n'* ]] || exit 1\n  }\n  check \"${MRPC_API_KEY:?}\"\n@id   check \"${MRPC_TERMINAL_ID:?}\"\n  {\n    printf '@key: %s\\n' \"$MRPC_API_KEY\"\n@id     printf 'id: %s\\n' \"$MRPC_TERMINAL_ID\"\n  } | curl -q --max-time 15 -sS -H @- -o /dev/null -w '%{http_code}\\n' '@url'\n)"
  },
  "csharp": {
    "label": "C#",
    "body": "using System;\nusing System.Net.Http;\n\nusing var http = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false });\nhttp.Timeout = TimeSpan.FromSeconds(15);\nusing var request = new HttpRequestMessage(HttpMethod.Get, \"@url\");\nstatic string Required(string name) =>\n    Environment.GetEnvironmentVariable(name) is string s && !string.IsNullOrWhiteSpace(s)\n        ? s : throw new InvalidOperationException(name);\nrequest.Headers.Add(\"@key\", Required(\"MRPC_API_KEY\"));\n@id request.Headers.Add(\"id\", Required(\"MRPC_TERMINAL_ID\"));\nusing var result = await http.SendAsync(request, HttpCompletionOption.ResponseHeadersRead);\nConsole.WriteLine((int)result.StatusCode);"
  },
  "python": {
    "label": "Python",
    "body": "import os\nfrom urllib.request import build_opener, HTTPRedirectHandler, Request\nfrom urllib.error import HTTPError\n\n\nclass NoRedirect(HTTPRedirectHandler):\n    def redirect_request(self, *args):\n        return None\n\n\nheaders = {\"@key\": os.environ[\"MRPC_API_KEY\"]}\n@id headers[\"id\"] = os.environ[\"MRPC_TERMINAL_ID\"]\nif not all(value.strip() for value in headers.values()):\n    raise SystemExit(\"Empty MetaRPC variable\")\nrequest = Request(\"@url\", headers=headers)\ntry:\n    with build_opener(NoRedirect).open(request, timeout=15) as result:\n        print(result.status)\nexcept HTTPError as error:\n    print(error.code)\n    error.close()"
  },
  "javascript": {
    "label": "Node.js",
    "body": "// Node.js 18+ · save as .mjs\nconst headers = { @key: process.env.MRPC_API_KEY };\n@id headers.id = process.env.MRPC_TERMINAL_ID;\nif (Object.values(headers).some(value => !value?.trim())) {\n  throw Error(\"Missing MetaRPC variable\");\n}\nconst result = await fetch(\"@url\", {\n  headers, redirect: \"manual\", signal: AbortSignal.timeout(15000)\n});\nconsole.log(result.status);\nawait result.body?.cancel();"
  },
  "go": {
    "label": "Go",
    "body": "package main\n\nimport (\n    \"fmt\"\n    \"net/http\"\n    \"os\"\n    \"strings\"\n    \"time\"\n)\n\nfunc required(name string) string {\n    value := os.Getenv(name)\n    if strings.TrimSpace(value) == \"\" { panic(name) }\n    return value\n}\n\nfunc main() {\n    client := http.Client{Timeout: 15*time.Second, CheckRedirect: func(*http.Request, []*http.Request) error {\n        return http.ErrUseLastResponse\n    }}\n    req, err := http.NewRequest(\"GET\", \"@url\", nil)\n    if err != nil { panic(err) }\n    req.Header.Set(\"@key\", required(\"MRPC_API_KEY\"))\n@id     req.Header.Set(\"id\", required(\"MRPC_TERMINAL_ID\"))\n    res, err := client.Do(req)\n    if err != nil { panic(err) }\n    defer res.Body.Close()\n    fmt.Println(res.StatusCode)\n}"
  },
  "java": {
    "label": "Java",
    "body": "// JDK 11+ · CheckAccess.java\nimport java.net.URI;\nimport java.net.http.*;\nimport java.time.Duration;\n\nclass CheckAccess {\n    static String required(String name) {\n        String value = System.getenv(name);\n        if (value == null || value.isBlank()) throw new IllegalStateException(name);\n        return value;\n    }\n\n    public static void main(String[] args) throws Exception {\n        var request = HttpRequest.newBuilder(URI.create(\"@url\"))\n            .timeout(Duration.ofSeconds(15))\n            .header(\"@key\", required(\"MRPC_API_KEY\"))\n@id             .header(\"id\", required(\"MRPC_TERMINAL_ID\"))\n            .GET().build();\n        var result = HttpClient.newHttpClient().send(request, HttpResponse.BodyHandlers.discarding());\n        System.out.println(result.statusCode());\n    }\n}"
  },
  "cpp": {
    "label": "C++",
    "body": "// C++17 · link with libcurl\n#include <curl/curl.h>\n#include <cstdlib>\n#include <iostream>\n#include <string>\n\nsize_t discard(char*, size_t n, size_t count, void*) { return n * count; }\n\nbool add(curl_slist*& headers, const char* field, const char* variable) {\n    auto value = std::getenv(variable);\n    if (!value || std::string(value).find_first_not_of(\" \\t\") == std::string::npos ||\n        std::string(value).find_first_of(\"\\r\\n\") != std::string::npos) return false;\n    auto next = curl_slist_append(headers, (std::string(field) + \": \" + value).c_str());\n    if (!next) return false;\n    headers = next;\n    return true;\n}\n\nint main() {\n    curl_slist* headers = nullptr;\n    if (!add(headers, \"@key\", \"MRPC_API_KEY\")) return 1;\n@id     if (!add(headers, \"id\", \"MRPC_TERMINAL_ID\")) { curl_slist_free_all(headers); return 1; }\n    auto c = curl_easy_init();\n    if (!c) { curl_slist_free_all(headers); return 1; }\n    curl_easy_setopt(c, CURLOPT_URL, \"@url\");\n    curl_easy_setopt(c, CURLOPT_HTTPHEADER, headers);\n    curl_easy_setopt(c, CURLOPT_TIMEOUT, 15L);\n    curl_easy_setopt(c, CURLOPT_WRITEFUNCTION, discard);\n    auto rc = curl_easy_perform(c);\n    long status = 0;\n    if (rc == CURLE_OK && curl_easy_getinfo(c, CURLINFO_RESPONSE_CODE, &status) == CURLE_OK)\n        std::cout << status << std::endl;\n    curl_easy_cleanup(c);\n    curl_slist_free_all(headers);\n    return status > 0 ? 0 : 1;\n}"
  },
  "ruby": {
    "label": "Ruby",
    "body": "require \"net/http\"\n\nuri = URI(\"@url\")\nrequest = Net::HTTP::Get.new(uri)\ndef required(name)\n  ENV.fetch(name).tap { |s| abort(name) if s.strip.empty? }\nend\nrequest[\"@key\"] = required(\"MRPC_API_KEY\")\n@id request[\"id\"] = required(\"MRPC_TERMINAL_ID\")\nNet::HTTP.start(uri.host, uri.port, use_ssl: uri.scheme == \"https\",\n                open_timeout: 15, read_timeout: 15) do |http|\n  http.request(request) { |response| puts response.code }\nend"
  },
  "rust": {
    "label": "Rust",
    "body": "// cargo add reqwest@0.13 --no-default-features --features blocking,native-tls\nuse std::{env, time::Duration};\n\nfn required(name: &str) -> String {\n    env::var(name).ok().filter(|v| !v.trim().is_empty()).expect(name)\n}\n\nfn main() -> Result<(), Box<dyn std::error::Error>> {\n    let client = reqwest::blocking::Client::builder()\n        .redirect(reqwest::redirect::Policy::none())\n        .timeout(Duration::from_secs(15)).build()?;\n    let result = client.get(\"@url\")\n        .header(\"@key\", required(\"MRPC_API_KEY\"))\n@id         .header(\"id\", required(\"MRPC_TERMINAL_ID\"))\n        .send()?;\n    println!(\"{}\", result.status().as_u16());\n    Ok(())\n}"
  }
};
