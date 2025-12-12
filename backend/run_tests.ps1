# Integration Tests for Library Management System
# Run with: powershell -ExecutionPolicy Bypass -File .\run_tests.ps1

Write-Host "🧪 Library Management System - Integration Tests" -ForegroundColor Cyan
Write-Host "=" * 60
Write-Host ""

# Base URL
$BASE_URL = "http://localhost:8000"

# Counters
$PASSED = 0
$FAILED = 0

# Helper function to test endpoint
function Test-Endpoint {
    param(
        [string]$Name,
        [string]$Url,
        [int]$ExpectedStatus,
        [string]$Method = "GET",
        [string]$Data = $null,
        [string]$Token = $null
    )
   
    Write-Host "Testing: $Name... " -NoNewline
   
    try {
        $headers = @{"Content-Type" = "application/json"}
        if ($Token) {
            $headers["Authorization"] = "Bearer $Token"
        }
       
        if ($Data) {
            $response = Invoke-WebRequest -Uri $Url -Method $Method -Headers $headers -Body $Data -UseBasicParsing
        } else {
            $response = Invoke-WebRequest -Uri $Url -Method $Method -Headers $headers -UseBasicParsing
        }
       
        if ($response.StatusCode -eq $ExpectedStatus) {
            Write-Host "✅ PASSED" -ForegroundColor Green
            $script:PASSED++
            return $true
        } else {
            Write-Host "❌ FAILED (Got $($response.StatusCode), expected $ExpectedStatus)" -ForegroundColor Red
            $script:FAILED++
            return $false
        }
    } catch {
        $statusCode = $_.Exception.Response.StatusCode.value__
        if ($statusCode -eq $ExpectedStatus) {
            Write-Host "✅ PASSED" -ForegroundColor Green
            $script:PASSED++
            return $true
        } else {
            Write-Host "❌ FAILED (Got $statusCode, expected $ExpectedStatus)" -ForegroundColor Red
            $script:FAILED++
            return $false
        }
    }
}

Write-Host "1. Health Check Tests"
Write-Host "-" * 40
Test-Endpoint -Name "Health check" -Url "$BASE_URL/health" -ExpectedStatus 200
Test-Endpoint -Name "Root endpoint" -Url "$BASE_URL/" -ExpectedStatus 200
Write-Host ""

Write-Host "2. Authentication Tests"
Write-Host "-" * 40

# Register new user
$registerData = @{
    email = "test@example.com"
    name = "Test User"
    password = "password123"
} | ConvertTo-Json

Test-Endpoint -Name "Register user" -Url "$BASE_URL/auth/register" -ExpectedStatus 201 -Method POST -Data $registerData

# Login and get token
try {
    $loginData = @{
        email = "admin@library.com"
        password = "admin123"
    } | ConvertTo-Json
   
    $loginResponse = Invoke-RestMethod -Uri "$BASE_URL/auth/login" -Method POST -ContentType "application/json" -Body $loginData
    $TOKEN = $loginResponse.access_token
   
    if ($TOKEN) {
        Write-Host "Testing: Login... " -NoNewline
        Write-Host "✅ PASSED (Token received)" -ForegroundColor Green
        $PASSED++
    }
} catch {
    Write-Host "Testing: Login... " -NoNewline
    Write-Host "❌ FAILED (No token)" -ForegroundColor Red
    $FAILED++
}

Write-Host ""

Write-Host "3. Books API Tests"
Write-Host "-" * 40
Test-Endpoint -Name "Get all books" -Url "$BASE_URL/books" -ExpectedStatus 200
Test-Endpoint -Name "Get book by ID" -Url "$BASE_URL/books/1" -ExpectedStatus 200
Test-Endpoint -Name "Search books" -Url "$BASE_URL/books?search=Harry" -ExpectedStatus 200
Test-Endpoint -Name "Filter by genre" -Url "$BASE_URL/books?genre=Fantasy" -ExpectedStatus 200

if ($TOKEN) {
    $bookData = @{
        title = "Test Book"
        author = "Test Author"
        genre = "Fiction"
    } | ConvertTo-Json
   
    Test-Endpoint -Name "Create book (admin)" -Url "$BASE_URL/books" -ExpectedStatus 201 -Method POST -Data $bookData -Token $TOKEN
}

Write-Host ""

Write-Host "4. Book Copies API Tests"
Write-Host "-" * 40
Test-Endpoint -Name "Get all copies" -Url "$BASE_URL/copies" -ExpectedStatus 200
Test-Endpoint -Name "Get copies of book 1" -Url "$BASE_URL/copies?book_id=1" -ExpectedStatus 200
Write-Host ""

Write-Host "5. User API Tests"
Write-Host "-" * 40
if ($TOKEN) {
    Test-Endpoint -Name "Get current user" -Url "$BASE_URL/users/me" -ExpectedStatus 200 -Token $TOKEN
}
Write-Host ""

Write-Host "6. Reservations API Tests"
Write-Host "-" * 40
if ($TOKEN) {
    Test-Endpoint -Name "Get user reservations" -Url "$BASE_URL/reservations" -ExpectedStatus 200 -Token $TOKEN
}
Write-Host ""

Write-Host "=" * 60
Write-Host "Test Results:"
Write-Host "✅ Passed: $PASSED" -ForegroundColor Green
Write-Host "❌ Failed: $FAILED" -ForegroundColor Red
Write-Host "Total: $($PASSED + $FAILED)"
Write-Host "=" * 60

if ($FAILED -eq 0) {
    Write-Host "🎉 All tests passed!" -ForegroundColor Green
    exit 0
} else {
    Write-Host "❌ Some tests failed" -ForegroundColor Red
    exit 1
}
