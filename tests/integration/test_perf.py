"""Performance smoke tests."""
import time
import statistics
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def measure_latency(endpoint: str, iterations: int = 100) -> list[float]:
    """Measure latency for an endpoint over multiple iterations."""
    latencies = []
    for _ in range(iterations):
        start = time.time()
        response = client.get(endpoint)
        duration_ms = (time.time() - start) * 1000
        assert response.status_code == 200
        latencies.append(duration_ms)
    return latencies


def calculate_p95(latencies: list[float]) -> float:
    """Calculate 95th percentile from latency measurements."""
    sorted_latencies = sorted(latencies)
    index = int(len(sorted_latencies) * 0.95)
    return sorted_latencies[index]


def test_hello_latency_p95():
    """Test that /hello p95 latency is under 500ms."""
    latencies = measure_latency("/hello", iterations=100)
    p95 = calculate_p95(latencies)
    mean = statistics.mean(latencies)
    
    print(f"\n/hello latency - mean: {mean:.2f}ms, p95: {p95:.2f}ms")
    
    # In test environment, should be well under 500ms
    assert p95 < 500, f"/hello p95 latency {p95:.2f}ms exceeds 500ms target"


def test_health_latency_p95():
    """Test that /health p95 latency is under 200ms."""
    latencies = measure_latency("/health", iterations=100)
    p95 = calculate_p95(latencies)
    mean = statistics.mean(latencies)
    
    print(f"\n/health latency - mean: {mean:.2f}ms, p95: {p95:.2f}ms")
    
    # In test environment, should be well under 200ms
    assert p95 < 200, f"/health p95 latency {p95:.2f}ms exceeds 200ms target"


def test_smoke_success_rate():
    """Test that 99% of requests succeed over 10-minute simulation (scaled down)."""
    total_requests = 600  # Simulating 10 minutes at 1 req/sec
    failures = 0
    
    for i in range(total_requests):
        endpoint = "/hello" if i % 2 == 0 else "/health"
        response = client.get(endpoint)
        if response.status_code != 200:
            failures += 1
    
    success_rate = ((total_requests - failures) / total_requests) * 100
    print(f"\nSuccess rate: {success_rate:.2f}% ({total_requests - failures}/{total_requests})")
    
    assert success_rate >= 99, f"Success rate {success_rate:.2f}% is below 99% target"
