param(
  [Parameter(Mandatory = $true)]
  [string]$Root,
  [int]$Port = 4185,
  [switch]$NoOpen
)

# Generic local preview server: uses only Windows' built-in HttpListener — no python/node needed.
# Usage: powershell -File serve_book.ps1 -Root book_v7 -Port 4185
$root = if ([IO.Path]::IsPathRooted($Root)) { $Root } else { Join-Path $PSScriptRoot $Root }
if (-not (Test-Path -LiteralPath (Join-Path $root "index.html"))) {
  Write-Host "Cannot find $root\index.html - make sure -Root points to the book directory (containing index.html)"
  exit 1
}
$rootFull = [IO.Path]::GetFullPath($root).TrimEnd([char[]]@('\', '/'))
$rootPrefix = $rootFull + [IO.Path]::DirectorySeparatorChar

$listener = New-Object System.Net.HttpListener
$listener.Prefixes.Add("http://127.0.0.1:$Port/")
try {
  $listener.Start()
} catch {
  Write-Host "Failed to start port $Port : $($_.Exception.Message)"
  Write-Host "Try another port: powershell -File serve_book.ps1 -Root $Root -Port 4186"
  exit 1
}

$url = "http://127.0.0.1:$Port/index.html"
Write-Host ""
Write-Host "  $root  ->  $url"
Write-Host "  Close this window to stop the preview."
Write-Host ""
if (-not $NoOpen) { Start-Process $url }

$types = @{
  ".html" = "text/html; charset=utf-8"
  ".css"  = "text/css; charset=utf-8"
  ".js"   = "application/javascript; charset=utf-8"
  ".json" = "application/json; charset=utf-8"
  ".png"  = "image/png"
  ".jpg"  = "image/jpeg"
  ".jpeg" = "image/jpeg"
  ".webp" = "image/webp"
  ".svg"  = "image/svg+xml"
  ".woff" = "font/woff"
  ".woff2"= "font/woff2"
  ".ttf"  = "font/ttf"
  ".mp3"  = "audio/mpeg"
  ".wav"  = "audio/wav"
}

while ($listener.IsListening) {
  try { $ctx = $listener.GetContext() } catch { break }
  $req = $ctx.Request
  $res = $ctx.Response
  $res.KeepAlive = $false
  try {
    $rel = [Uri]::UnescapeDataString($req.Url.AbsolutePath)
    if ($rel -eq "/" -or $rel -eq "") { $rel = "/index.html" }
    $rel = $rel.TrimStart("/") -replace "/", "\"
    $full = [IO.Path]::GetFullPath((Join-Path $root $rel))
    # Compare against the directory prefix, not a bare string prefix: C:\book2\ must not pass for C:\book.
    if (-not $full.StartsWith($rootPrefix, [StringComparison]::OrdinalIgnoreCase) -or -not (Test-Path -LiteralPath $full -PathType Leaf)) {
      $res.StatusCode = 404
      $body = [Text.Encoding]::UTF8.GetBytes("Not found")
      $res.ContentType = "text/plain; charset=utf-8"
      $res.OutputStream.Write($body, 0, $body.Length)
    } else {
      $ext = [IO.Path]::GetExtension($full).ToLowerInvariant()
      $res.ContentType = if ($types.ContainsKey($ext)) { $types[$ext] } else { "application/octet-stream" }
      $res.Headers.Add("Cache-Control", "no-store")
      $bytes = [IO.File]::ReadAllBytes($full)
      $res.ContentLength64 = $bytes.Length
      $res.OutputStream.Write($bytes, 0, $bytes.Length)
    }
  } catch {
    try { $res.StatusCode = 500 } catch {}
  } finally {
    try { $res.OutputStream.Close() } catch {}
    try { $res.Close() } catch {}
  }
}