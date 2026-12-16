# C++ · MetaRPC HTTP examples

Look up the product heading. Each example is independent. Use placeholder values for review. Only run code privately with your own connection. Never paste secrets into a chat. cTrader and TradeLocker use demo accounts here.

## MT5 · GET /AccountSummary

```cpp
// C++17 · link with libcurl
#include <curl/curl.h>
#include <cstdlib>
#include <iostream>
#include <string>

size_t discard(char*, size_t n, size_t count, void*) { return n * count; }

bool add(curl_slist*& headers, const char* field, const char* variable) {
    auto value = std::getenv(variable);
    if (!value || std::string(value).find_first_not_of(" \t") == std::string::npos ||
        std::string(value).find_first_of("\r\n") != std::string::npos) return false;
    auto next = curl_slist_append(headers, (std::string(field) + ": " + value).c_str());
    if (!next) return false;
    headers = next;
    return true;
}

int main() {
    curl_slist* headers = nullptr;
    if (!add(headers, "APIKey", "MRPC_API_KEY")) return 1;
    if (!add(headers, "id", "MRPC_TERMINAL_ID")) { curl_slist_free_all(headers); return 1; }
    auto c = curl_easy_init();
    if (!c) { curl_slist_free_all(headers); return 1; }
    curl_easy_setopt(c, CURLOPT_URL, "https://mt5.mrpc.pro/AccountSummary");
    curl_easy_setopt(c, CURLOPT_HTTPHEADER, headers);
    curl_easy_setopt(c, CURLOPT_TIMEOUT, 15L);
    curl_easy_setopt(c, CURLOPT_WRITEFUNCTION, discard);
    auto rc = curl_easy_perform(c);
    long status = 0;
    if (rc == CURLE_OK && curl_easy_getinfo(c, CURLINFO_RESPONSE_CODE, &status) == CURLE_OK)
        std::cout << status << std::endl;
    curl_easy_cleanup(c);
    curl_slist_free_all(headers);
    return status > 0 ? 0 : 1;
}
```

## MT4 · GET /AccountSummary

```cpp
// C++17 · link with libcurl
#include <curl/curl.h>
#include <cstdlib>
#include <iostream>
#include <string>

size_t discard(char*, size_t n, size_t count, void*) { return n * count; }

bool add(curl_slist*& headers, const char* field, const char* variable) {
    auto value = std::getenv(variable);
    if (!value || std::string(value).find_first_not_of(" \t") == std::string::npos ||
        std::string(value).find_first_of("\r\n") != std::string::npos) return false;
    auto next = curl_slist_append(headers, (std::string(field) + ": " + value).c_str());
    if (!next) return false;
    headers = next;
    return true;
}

int main() {
    curl_slist* headers = nullptr;
    if (!add(headers, "APIKey", "MRPC_API_KEY")) return 1;
    if (!add(headers, "id", "MRPC_TERMINAL_ID")) { curl_slist_free_all(headers); return 1; }
    auto c = curl_easy_init();
    if (!c) { curl_slist_free_all(headers); return 1; }
    curl_easy_setopt(c, CURLOPT_URL, "https://mt4.mrpc.pro/AccountSummary");
    curl_easy_setopt(c, CURLOPT_HTTPHEADER, headers);
    curl_easy_setopt(c, CURLOPT_TIMEOUT, 15L);
    curl_easy_setopt(c, CURLOPT_WRITEFUNCTION, discard);
    auto rc = curl_easy_perform(c);
    long status = 0;
    if (rc == CURLE_OK && curl_easy_getinfo(c, CURLINFO_RESPONSE_CODE, &status) == CURLE_OK)
        std::cout << status << std::endl;
    curl_easy_cleanup(c);
    curl_slist_free_all(headers);
    return status > 0 ? 0 : 1;
}
```

## Trade Copier · GET /CopiersByApiKey

```cpp
// C++17 · link with libcurl
#include <curl/curl.h>
#include <cstdlib>
#include <iostream>
#include <string>

size_t discard(char*, size_t n, size_t count, void*) { return n * count; }

bool add(curl_slist*& headers, const char* field, const char* variable) {
    auto value = std::getenv(variable);
    if (!value || std::string(value).find_first_not_of(" \t") == std::string::npos ||
        std::string(value).find_first_of("\r\n") != std::string::npos) return false;
    auto next = curl_slist_append(headers, (std::string(field) + ": " + value).c_str());
    if (!next) return false;
    headers = next;
    return true;
}

int main() {
    curl_slist* headers = nullptr;
    if (!add(headers, "ApiKey", "MRPC_API_KEY")) return 1;
    auto c = curl_easy_init();
    if (!c) { curl_slist_free_all(headers); return 1; }
    curl_easy_setopt(c, CURLOPT_URL, "https://copy.mrpc.pro/CopiersByApiKey");
    curl_easy_setopt(c, CURLOPT_HTTPHEADER, headers);
    curl_easy_setopt(c, CURLOPT_TIMEOUT, 15L);
    curl_easy_setopt(c, CURLOPT_WRITEFUNCTION, discard);
    auto rc = curl_easy_perform(c);
    long status = 0;
    if (rc == CURLE_OK && curl_easy_getinfo(c, CURLINFO_RESPONSE_CODE, &status) == CURLE_OK)
        std::cout << status << std::endl;
    curl_easy_cleanup(c);
    curl_slist_free_all(headers);
    return status > 0 ? 0 : 1;
}
```

## cTrader · GET /AccountSummary

```cpp
// C++17 · link with libcurl
#include <curl/curl.h>
#include <cstdlib>
#include <iostream>
#include <string>

size_t discard(char*, size_t n, size_t count, void*) { return n * count; }

bool add(curl_slist*& headers, const char* field, const char* variable) {
    auto value = std::getenv(variable);
    if (!value || std::string(value).find_first_not_of(" \t") == std::string::npos ||
        std::string(value).find_first_of("\r\n") != std::string::npos) return false;
    auto next = curl_slist_append(headers, (std::string(field) + ": " + value).c_str());
    if (!next) return false;
    headers = next;
    return true;
}

int main() {
    curl_slist* headers = nullptr;
    if (!add(headers, "APIKey", "MRPC_API_KEY")) return 1;
    if (!add(headers, "id", "MRPC_TERMINAL_ID")) { curl_slist_free_all(headers); return 1; }
    auto c = curl_easy_init();
    if (!c) { curl_slist_free_all(headers); return 1; }
    curl_easy_setopt(c, CURLOPT_URL, "https://ct.mrpc.pro/AccountSummary");
    curl_easy_setopt(c, CURLOPT_HTTPHEADER, headers);
    curl_easy_setopt(c, CURLOPT_TIMEOUT, 15L);
    curl_easy_setopt(c, CURLOPT_WRITEFUNCTION, discard);
    auto rc = curl_easy_perform(c);
    long status = 0;
    if (rc == CURLE_OK && curl_easy_getinfo(c, CURLINFO_RESPONSE_CODE, &status) == CURLE_OK)
        std::cout << status << std::endl;
    curl_easy_cleanup(c);
    curl_slist_free_all(headers);
    return status > 0 ? 0 : 1;
}
```

## TradeLocker · GET /AccountSummary

```cpp
// C++17 · link with libcurl
#include <curl/curl.h>
#include <cstdlib>
#include <iostream>
#include <string>

size_t discard(char*, size_t n, size_t count, void*) { return n * count; }

bool add(curl_slist*& headers, const char* field, const char* variable) {
    auto value = std::getenv(variable);
    if (!value || std::string(value).find_first_not_of(" \t") == std::string::npos ||
        std::string(value).find_first_of("\r\n") != std::string::npos) return false;
    auto next = curl_slist_append(headers, (std::string(field) + ": " + value).c_str());
    if (!next) return false;
    headers = next;
    return true;
}

int main() {
    curl_slist* headers = nullptr;
    if (!add(headers, "APIKey", "MRPC_API_KEY")) return 1;
    if (!add(headers, "id", "MRPC_TERMINAL_ID")) { curl_slist_free_all(headers); return 1; }
    auto c = curl_easy_init();
    if (!c) { curl_slist_free_all(headers); return 1; }
    curl_easy_setopt(c, CURLOPT_URL, "https://tl.mrpc.pro/AccountSummary");
    curl_easy_setopt(c, CURLOPT_HTTPHEADER, headers);
    curl_easy_setopt(c, CURLOPT_TIMEOUT, 15L);
    curl_easy_setopt(c, CURLOPT_WRITEFUNCTION, discard);
    auto rc = curl_easy_perform(c);
    long status = 0;
    if (rc == CURLE_OK && curl_easy_getinfo(c, CURLINFO_RESPONSE_CODE, &status) == CURLE_OK)
        std::cout << status << std::endl;
    curl_easy_cleanup(c);
    curl_slist_free_all(headers);
    return status > 0 ? 0 : 1;
}
```

## Cloud EA · GET /Account/Terminals

```cpp
// C++17 · link with libcurl
#include <curl/curl.h>
#include <cstdlib>
#include <iostream>
#include <string>

size_t discard(char*, size_t n, size_t count, void*) { return n * count; }

bool add(curl_slist*& headers, const char* field, const char* variable) {
    auto value = std::getenv(variable);
    if (!value || std::string(value).find_first_not_of(" \t") == std::string::npos ||
        std::string(value).find_first_of("\r\n") != std::string::npos) return false;
    auto next = curl_slist_append(headers, (std::string(field) + ": " + value).c_str());
    if (!next) return false;
    headers = next;
    return true;
}

int main() {
    curl_slist* headers = nullptr;
    if (!add(headers, "APIKey", "MRPC_API_KEY")) return 1;
    auto c = curl_easy_init();
    if (!c) { curl_slist_free_all(headers); return 1; }
    curl_easy_setopt(c, CURLOPT_URL, "https://back.mrpc.pro/Account/Terminals");
    curl_easy_setopt(c, CURLOPT_HTTPHEADER, headers);
    curl_easy_setopt(c, CURLOPT_TIMEOUT, 15L);
    curl_easy_setopt(c, CURLOPT_WRITEFUNCTION, discard);
    auto rc = curl_easy_perform(c);
    long status = 0;
    if (rc == CURLE_OK && curl_easy_getinfo(c, CURLINFO_RESPONSE_CODE, &status) == CURLE_OK)
        std::cout << status << std::endl;
    curl_easy_cleanup(c);
    curl_slist_free_all(headers);
    return status > 0 ? 0 : 1;
}
```
