# Build professional Word .docx report from academic markdown using Word COM Automation
$ErrorActionPreference = 'Stop'
$ProjectRoot = Split-Path $PSScriptRoot -Parent
$MdPath = Join-Path $ProjectRoot 'deliverables/BAO_CAO_DO_AN_NHOM18.md'
$DocxPath = Join-Path $ProjectRoot 'deliverables/BAO_CAO_DO_AN_NHOM18.docx'
$PdfPath = Join-Path $ProjectRoot 'deliverables/BAO_CAO_DO_AN_NHOM18.pdf'

Write-Host "Reading Markdown content from $MdPath..."
$Lines = [System.IO.File]::ReadAllLines($MdPath, [System.Text.Encoding]::UTF8)

Write-Host "Initializing Microsoft Word COM Object..."
$Word = New-Object -ComObject Word.Application
$Word.Visible = $false
$Word.DisplayAlerts = 0

try {
    $Doc = $Word.Documents.Add()
    
    # 1. Page Setup: A4, Margins (Left 3.0cm = 85.05pt, Right 2.0cm = 56.7pt, Top 2.5cm = 70.875pt, Bottom 2.5cm = 70.875pt)
    $Doc.PageSetup.PaperSize = 7 # wdPaperA4
    $Doc.PageSetup.TopMargin = 70.875
    $Doc.PageSetup.BottomMargin = 70.875
    $Doc.PageSetup.LeftMargin = 85.05
    $Doc.PageSetup.RightMargin = 56.7

    # 2. Configure Native Styles
    # Normal Style
    $NormalStyle = $Doc.Styles.Item(-1) # wdStyleNormal
    $NormalStyle.Font.Name = 'Times New Roman'
    $NormalStyle.Font.Size = 13
    $NormalStyle.Font.Color = 0 # Black
    $NormalStyle.ParagraphFormat.LineSpacingRule = 1 # 1.5 lines
    $NormalStyle.ParagraphFormat.LineSpacing = 18
    $NormalStyle.ParagraphFormat.SpaceAfter = 6
    $NormalStyle.ParagraphFormat.SpaceBefore = 0
    $NormalStyle.ParagraphFormat.Alignment = 3 # wdAlignParagraphJustify

    # Heading 1 Style
    $H1Style = $Doc.Styles.Item(-2) # wdStyleHeading1
    $H1Style.Font.Name = 'Times New Roman'
    $H1Style.Font.Size = 16
    $H1Style.Font.Bold = $true
    $H1Style.Font.Color = 0
    $H1Style.ParagraphFormat.LineSpacingRule = 1
    $H1Style.ParagraphFormat.SpaceBefore = 12
    $H1Style.ParagraphFormat.SpaceAfter = 6
    $H1Style.ParagraphFormat.KeepWithNext = $true
    $H1Style.ParagraphFormat.Alignment = 0 # Left

    # Heading 2 Style
    $H2Style = $Doc.Styles.Item(-3) # wdStyleHeading2
    $H2Style.Font.Name = 'Times New Roman'
    $H2Style.Font.Size = 14
    $H2Style.Font.Bold = $true
    $H2Style.Font.Color = 0
    $H2Style.ParagraphFormat.LineSpacingRule = 1
    $H2Style.ParagraphFormat.SpaceBefore = 10
    $H2Style.ParagraphFormat.SpaceAfter = 4
    $H2Style.ParagraphFormat.KeepWithNext = $true
    $H2Style.ParagraphFormat.Alignment = 0

    # Heading 3 Style
    $H3Style = $Doc.Styles.Item(-4) # wdStyleHeading3
    $H3Style.Font.Name = 'Times New Roman'
    $H3Style.Font.Size = 13
    $H3Style.Font.Bold = $true
    $H3Style.Font.Color = 0
    $H3Style.ParagraphFormat.LineSpacingRule = 1
    $H3Style.ParagraphFormat.SpaceBefore = 8
    $H3Style.ParagraphFormat.SpaceAfter = 3
    $H3Style.ParagraphFormat.KeepWithNext = $true
    $H3Style.ParagraphFormat.Alignment = 0

    # Selection builder
    $Selection = $Word.Selection
    
    $i = 0
    $total = $Lines.Count
    $inTable = $false
    $tableRows = @()
    $sectionCreated = $false

    while ($i -lt $total) {
        $line = $Lines[$i].Trim()

        # Check for page break
        if ($line -eq '\newpage') {
            $Selection.InsertBreak(7) # wdPageBreak
            $i++
            continue
        }

        # Check for section break at Chapter 1
        if ($line -match '^#\s+CH.*1' -and -not $sectionCreated) {
            $Selection.InsertBreak(2) # wdSectionBreakNextPage
            $sectionCreated = $true
            # Configure Section 1 headers/footers
            $Sec1 = $Doc.Sections.Item(1)
            $Sec1.PageSetup.DifferentFirstPageHeaderFooter = $true
            $Footer1 = $Sec1.Footers.Item(1)
            $Footer1.PageNumbers.NumberStyle = 2 # wdPageNumberStyleLowercaseRoman (i, ii, iii)
            $Footer1.PageNumbers.RestartNumberingAtSection = $true
            $Footer1.PageNumbers.StartingNumber = 1
            $Footer1.Range.ParagraphFormat.Alignment = 1 # Center
            $null = $Footer1.PageNumbers.Add()

            # Configure Section 2 headers/footers
            $Sec2 = $Doc.Sections.Item(2)
            $Sec2.Headers.Item(1).LinkToPrevious = $false
            $Sec2.Footers.Item(1).LinkToPrevious = $false
            $Footer2 = $Sec2.Footers.Item(1)
            $Footer2.PageNumbers.NumberStyle = 0 # wdPageNumberStyleArabic (1, 2, 3)
            $Footer2.PageNumbers.RestartNumberingAtSection = $true
            $Footer2.PageNumbers.StartingNumber = 1
            $Footer2.Range.ParagraphFormat.Alignment = 1 # Center
            $null = $Footer2.PageNumbers.Add()
        }

        # Table parsing
        if ($line.StartsWith('|') -and $line.EndsWith('|')) {
            if ($line -match '^\|\s*[-:]+\s*\|') {
                $i++
                continue
            }
            $inTable = $true
            $cells = $line.Trim('|').Split('|') | ForEach-Object { $_.Trim().Replace('<br/>', "`n") }
            $tableRows += ,$cells
            $i++
            continue
        } else {
            if ($inTable -and $tableRows.Count -gt 0) {
                # Render Table
                $numRows = $tableRows.Count
                $numCols = $tableRows[0].Count
                $TableRange = $Selection.Range
                $Table = $Doc.Tables.Add($TableRange, $numRows, $numCols)
                $Table.Borders.Enable = $true
                $Table.Borders.InsideColor = 0xD1D5DB
                $Table.Borders.OutsideColor = 0x6B7280
                $Table.Rows.AllowBreakAcrossPages = $false
                $Table.Rows.Item(1).HeadingFormat = $true # Repeat header row

                for ($r = 1; $r -le $numRows; $r++) {
                    for ($c = 1; $c -le $numCols; $c++) {
                        $cellText = [string]$tableRows[$r-1][$c-1]
                        $Cell = $Table.Cell($r, $c)
                        $Cell.Range.Text = $cellText
                        $Cell.Range.Font.Name = 'Times New Roman'
                        $Cell.Range.Font.Size = 10.5
                        $Cell.Range.ParagraphFormat.SpaceBefore = 2
                        $Cell.Range.ParagraphFormat.SpaceAfter = 2
                        $Cell.Range.ParagraphFormat.LineSpacingRule = 0 # Single
                        if ($r -eq 1) {
                            $Cell.Range.Font.Bold = $true
                            $Cell.Shading.BackgroundPatternColor = 0xEFF6FF
                            $Cell.Range.ParagraphFormat.Alignment = 1 # Center
                        } else {
                            if ($r % 2 -eq 0) {
                                $Cell.Shading.BackgroundPatternColor = 0xF9FAFB
                            }
                        }
                    }
                }
                $Table.AutoFitBehavior(2) # wdAutoFitWindow
                $Selection.SetRange($Table.Range.End, $Table.Range.End)
                $Selection.TypeParagraph()
                $inTable = $false
                $tableRows = @()
            }
        }

        # Empty line or horizontal rule
        if ([string]::IsNullOrWhiteSpace($line) -or $line -eq '\' -or $line -eq '---') {
            $i++
            continue
        }

        # TOC Marker
        if ($line.StartsWith('*(') -and $line.EndsWith(')*') -and $line.Length -gt 10) {
            $TocRange = $Selection.Range
            $null = $Doc.TablesOfContents.Add($TocRange, $true, 1, 3, $false, '', $true, $true)
            $Selection.SetRange($TocRange.End, $TocRange.End)
            $Selection.TypeParagraph()
            $i++
            continue
        }

        # Image parsing: ![Alt text](image_path)
        if ($line -match '^!\[(.*?)\]\((.*?)\)') {
            $alt = $matches[1]
            $relPath = $matches[2].Replace('../', '')
            $fullImgPath = Join-Path $ProjectRoot $relPath
            if (Test-Path $fullImgPath) {
                $Shape = $Selection.InlineShapes.AddPicture($fullImgPath, $false, $true)
                $Shape.LockAspectRatio = $true
                if ($Shape.Width -gt 450) {
                    $Shape.Width = 450
                }
                $Selection.ParagraphFormat.Alignment = 1 # Center
                $Selection.TypeParagraph()
            } else {
                Write-Warning "Image not found: $fullImgPath"
            }
            $i++
            continue
        }

        # Headings
        if ($line.StartsWith('# ')) {
            $title = $line.Substring(2).Trim()
            $Selection.Style = $H1Style
            $Selection.TypeText($title)
            $Selection.TypeParagraph()
        } elseif ($line.StartsWith('## ')) {
            $title = $line.Substring(3).Trim()
            $Selection.Style = $H2Style
            $Selection.TypeText($title)
            $Selection.TypeParagraph()
        } elseif ($line.StartsWith('### ')) {
            $title = $line.Substring(4).Trim()
            $Selection.Style = $H3Style
            $Selection.TypeText($title)
            $Selection.TypeParagraph()
        } else {
            # Regular Paragraph
            $cleanLine = $line.Replace('**', '').Replace('*', '')
            
            # Check if this is a caption
            $isCaption = $line -match '^\*(H\S+|B\S+)\s+\d' -or $line -match '^(H\S+|B\S+)\s+\d'
            
            $Selection.Style = $NormalStyle
            if ($isCaption) {
                $Selection.ParagraphFormat.Alignment = 1 # Center
                $Selection.Font.Italic = $true
                $Selection.Font.Bold = $true
                $Selection.Font.Size = 11
                $Selection.ParagraphFormat.FirstLineIndent = 0
            } else {
                $Selection.ParagraphFormat.Alignment = 3 # Justify
                $Selection.Font.Italic = $false
                $Selection.Font.Bold = $false
                $Selection.Font.Size = 13
                $Selection.ParagraphFormat.FirstLineIndent = 28.35 # 1.0 cm
            }
            $Selection.TypeText($cleanLine)
            $Selection.TypeParagraph()
        }

        $i++
    }

    Write-Host "Updating Table of Contents and pagination..."
    $Doc.Repaginate()
    foreach ($Toc in $Doc.TablesOfContents) {
        $Toc.Update()
    }

    Write-Host "Saving Word document to $DocxPath..."
    $Doc.SaveAs2($DocxPath, 16) # wdFormatXMLDocument (.docx)

    Write-Host "Exporting PDF to $PdfPath..."
    $Doc.ExportAsFixedFormat($PdfPath, 17) # wdExportFormatPDF

    $pageCount = $Doc.ComputeStatistics(2) # wdStatisticPages
    Write-Host "Successfully generated Word report: $pageCount pages."

} finally {
    if ($Doc) { $Doc.Close(0) }
    $Word.Quit()
    [Runtime.InteropServices.Marshal]::ReleaseComObject($Word) | Out-Null
}
