from app.services.network import get_network_diagnostics


def diagnose_network():
    network = get_network_diagnostics()

    issues = []
    recommendations = []

    internet = network.get("internet_available", False)
    dns = network.get("dns_available", False)
    gateway = network.get("gateway_reachable", False)

    dns_latency = network.get("dns_latency_ms")
    tcp_latency = network.get("internet_latency_ms")

    if not gateway and not internet:
        issues.append({
            "issue": "Gateway connectivity not confirmed",
            "severity": "warning",
            "possible_cause": (
                "The gateway did not respond to the TCP port 80 check. "
                "This does not prove the gateway is offline."
            )
        })

        recommendations.append(
            "Check your local network connection and router status."
        )

    if not dns:
        issues.append({
            "issue": "DNS resolution failed",
            "severity": "high",
            "possible_cause": (
                "The configured DNS resolver could not resolve the test domain."
            )
        })

        recommendations.append(
            "Check your DNS configuration and network connection."
        )

    if not internet:
        issues.append({
            "issue": "Internet connection unavailable",
            "severity": "high",
            "possible_cause": (
                "A TCP connection to the internet test server could not be established."
            )
        })

        recommendations.append(
            "Check router connectivity and whether your internet service is available."
        )

    if dns_latency is not None and dns_latency > 500:
        issues.append({
            "issue": "High DNS response time",
            "severity": "warning",
            "possible_cause": "DNS resolution took longer than expected."
        })

        recommendations.append(
            "Check network congestion or try another trusted DNS resolver."
        )

    if tcp_latency is not None and tcp_latency > 1000:
        issues.append({
            "issue": "High TCP connection time",
            "severity": "warning",
            "possible_cause": (
                "Establishing a connection to the test server took a long time."
            )
        })

        recommendations.append(
            "Check network stability and possible congestion."
        )

    if not issues:
        status = "healthy"
        summary = "No network problems detected by current checks."
    elif any(issue["severity"] == "high" for issue in issues):
        status = "attention_required"
        summary = "Potential network connectivity problems detected."
    else:
        status = "degraded"
        summary = "Some network performance concerns were detected."

    return {
        "status": status,
        "summary": summary,
        "issues": issues,
        "recommendations": recommendations,
        "measurements": network
    }
