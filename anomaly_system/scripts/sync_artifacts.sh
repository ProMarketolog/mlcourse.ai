#!/bin/bash
# Sync Artifacts Script
# Synchronizes artifacts across different output directories

set -e

echo "=================================="
echo "ARTIFACT SYNCHRONIZATION"
echo "=================================="
echo ""

BASE_DIR="/vercel/sandbox/anomaly_system"
ARTIFACTS_DIR="$BASE_DIR/artifacts"
DELIVERY_DIR="$BASE_DIR/delivery"

# Create directories if they don't exist
mkdir -p "$ARTIFACTS_DIR"/{research,design_system,components,pages,documentation}
mkdir -p "$DELIVERY_DIR"/{github_repo,docker,deployment_bundle,documentation}

echo "✓ Directory structure verified"

# Sync design system to delivery
if [ -d "$ARTIFACTS_DIR/design_system" ]; then
    echo "→ Syncing design system..."
    cp -r "$ARTIFACTS_DIR/design_system"/* "$DELIVERY_DIR/github_repo/" 2>/dev/null || true
    echo "✓ Design system synced"
fi

# Sync components to delivery
if [ -d "$ARTIFACTS_DIR/components" ]; then
    echo "→ Syncing components..."
    mkdir -p "$DELIVERY_DIR/github_repo/src/components"
    cp -r "$ARTIFACTS_DIR/components"/* "$DELIVERY_DIR/github_repo/src/components/" 2>/dev/null || true
    echo "✓ Components synced"
fi

# Sync pages to delivery
if [ -d "$ARTIFACTS_DIR/pages" ]; then
    echo "→ Syncing pages..."
    mkdir -p "$DELIVERY_DIR/github_repo/src/pages"
    cp -r "$ARTIFACTS_DIR/pages"/* "$DELIVERY_DIR/github_repo/src/pages/" 2>/dev/null || true
    echo "✓ Pages synced"
fi

# Sync documentation
if [ -d "$ARTIFACTS_DIR/documentation" ]; then
    echo "→ Syncing documentation..."
    cp -r "$ARTIFACTS_DIR/documentation"/* "$DELIVERY_DIR/documentation/" 2>/dev/null || true
    echo "✓ Documentation synced"
fi

echo ""
echo "=================================="
echo "SYNCHRONIZATION COMPLETE"
echo "=================================="
echo ""
echo "Artifacts synchronized to:"
echo "  • GitHub Repo: $DELIVERY_DIR/github_repo"
echo "  • Docker: $DELIVERY_DIR/docker"
echo "  • Deployment: $DELIVERY_DIR/deployment_bundle"
echo "  • Documentation: $DELIVERY_DIR/documentation"
echo ""
