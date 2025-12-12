#!/bin/bash

# Integration Tests for Library Management System
# Run with: ./run_tests.sh

echo "🧪 Library Management System - Integration Tests"
echo "================================================="
echo ""

# Base URL
BASE_URL="http://localhost:8000"

# Counters
PASSED=0
FAILED=0

# Helper function to test endpoint
test_endpoint() {
    local name=$1
    local url=$2
    local expected_status=$3
    local method=${4:-GET}
    local data=$5
    local token=$6
   
    echo -n "Testing: $name... "
   
    if [ -z "$data" ]; then
        if [ -z "$token" ]; then
            response=$(curl -s -w "\n%{http_code}" -X "$method" "$url")
        else
            response=$(curl -s -w "\n%{http_code}" -X "$method" -H "Authorization: Bearer $token" "$url")
        fi
    else
        if [ -z "$token" ]; then
            response=$(curl -s -w "\n%{http_code}" -X "$method" -H "Content-Type: application/json" -d "$data" "$url")
        else
            response=$(curl -s -w "\n%{http_code}" -X "$method" -H "Content-Type: application/json" -H "Authorization: Bearer $token" -d "$data" "$url")
        fi
    fi
   
    status=$(echo "$response" | tail -n1)
    body=$(echo "$response" | sed '$d')
   
    if [ "$status" = "$expected_status" ]; then
        echo "✅ PASSED"
        ((PASSED++))
        return 0
    else
        echo "❌ FAILED (Got $status, expected $expected_status)"
        ((FAILED++))
        return 1
    fi
}

echo "1. Health Check Tests"
echo "---------------------"
test_endpoint "Health check" "$BASE_URL/health" "200"
test_endpoint "Root endpoint" "$BASE_URL/" "200"
echo ""

echo "2. Authentication Tests"
echo "-----------------------"

# Register new user
test_endpoint "Register user" "$BASE_URL/auth/register" "201" "POST" '{
  "email": "test@example.com",
  "name": "Test User",
  "password": "password123"
}'

# Login and get token
login_response=$(curl -s -X POST "$BASE_URL/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@library.com","password":"admin123"}')

TOKEN=$(echo "$login_response" | grep -o '"access_token":"[^"]*"' | cut -d'"' -f4)

if [ -n "$TOKEN" ]; then
    echo "Testing: Login... ✅ PASSED (Token received)"
    ((PASSED++))
else
    echo "Testing: Login... ❌ FAILED (No token)"
    ((FAILED++))
fi

echo ""

echo "3. Books API Tests"
echo "-------------------"
test_endpoint "Get all books" "$BASE_URL/books" "200"
test_endpoint "Get book by ID" "$BASE_URL/books/1" "200"
test_endpoint "Search books" "$BASE_URL/books?search=Harry" "200"
test_endpoint "Filter by genre" "$BASE_URL/books?genre=Fantasy" "200"

if [ -n "$TOKEN" ]; then
    test_endpoint "Create book (admin)" "$BASE_URL/books" "201" "POST" '{
      "title": "Test Book",
      "author": "Test Author",
      "genre": "Fiction"
    }' "$TOKEN"
fi

echo ""

echo "4. Book Copies API Tests"
echo "------------------------"
test_endpoint "Get all copies" "$BASE_URL/copies" "200"
test_endpoint "Get copies of book 1" "$BASE_URL/copies?book_id=1" "200"
echo ""

echo "5. User API Tests"
echo "-----------------"
if [ -n "$TOKEN" ]; then
    test_endpoint "Get current user" "$BASE_URL/users/me" "200" "GET" "" "$TOKEN"
fi
echo ""

echo "6. Reservations API Tests"
echo "-------------------------"
if [ -n "$TOKEN" ]; then
    test_endpoint "Get user reservations" "$BASE_URL/reservations" "200" "GET" "" "$TOKEN"
fi
echo ""

echo "================================================="
echo "Test Results:"
echo "✅ Passed: $PASSED"
echo "❌ Failed: $FAILED"
echo "Total: $((PASSED + FAILED))"
echo "================================================="

if [ $FAILED -eq 0 ]; then
    echo "🎉 All tests passed!"
    exit 0
else
    echo "❌ Some tests failed"
    exit 1
fi
