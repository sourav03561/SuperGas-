import AppKit

func crop(imagePath: String, x: CGFloat, y: CGFloat, width: CGFloat, height: CGFloat, outputPath: String) {
    guard let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: imagePath) as CFURL, nil),
          let img = CGImageSourceCreateImageAtIndex(src, 0, nil) else {
        print("Failed to load \(imagePath)")
        return
    }
    
    let rect = CGRect(x: x, y: y, width: width, height: height)
    guard let cropped = img.cropping(to: rect) else {
        print("Failed to crop \(imagePath)")
        return
    }
    
    let destUrl = URL(fileURLWithPath: outputPath) as CFURL
    guard let dest = CGImageDestinationCreateWithURL(destUrl, "public.png" as CFString, 1, nil) else {
        print("Failed to create dest")
        return
    }
    CGImageDestinationAddImage(dest, cropped, nil)
    CGImageDestinationFinalize(dest)
    print("Exported \(outputPath): \(width)x\(height)")
}

let basePath = "/Users/soravsarkar/Desktop/SuperGas-"
let outDir = "/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/assets/cutouts"

// 1. Dashboard Crops
// Top KPI row
crop(imagePath: "\(basePath)/02_dashboard.png", x: 260, y: 135, width: 1140, height: 95, outputPath: "\(outDir)/kpi_row.png")
// Quick Actions panel
crop(imagePath: "\(basePath)/02_dashboard.png", x: 990, y: 245, width: 410, height: 285, outputPath: "\(outDir)/quick_actions.png")
// Cylinder summary bars
crop(imagePath: "\(basePath)/02_dashboard.png", x: 260, y: 245, width: 710, height: 285, outputPath: "\(outDir)/cylinder_summary.png")

// 2. Create Invoice Modal
crop(imagePath: "\(basePath)/09_create_invoice.png", x: 260, y: 120, width: 1140, height: 740, outputPath: "\(outDir)/create_invoice_modal.png")

// 3. Due Cylinders Table
crop(imagePath: "\(basePath)/06_due_cylinders.png", x: 260, y: 130, width: 1140, height: 720, outputPath: "\(outDir)/due_cylinders_table.png")

// 4. Inventory Stock Cards
crop(imagePath: "\(basePath)/21_inventory_dashboard.png", x: 260, y: 130, width: 1140, height: 720, outputPath: "\(outDir)/inventory_stock_grid.png")

// 5. Reports Hub
crop(imagePath: "\(basePath)/28_reports_hub.png", x: 260, y: 130, width: 1140, height: 720, outputPath: "\(outDir)/reports_analytics_cards.png")
