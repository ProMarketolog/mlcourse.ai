// Component Variants - Atomic Design System
export const buttonVariants = {
  base: "inline-flex items-center justify-center rounded-md font-medium transition-colors focus:outline-none focus:ring-2 focus:ring-offset-2",
  variants: {
    variant: {
      primary: "bg-primary-500 text-white hover:bg-primary-600 focus:ring-primary-500",
      secondary: "bg-secondary-500 text-white hover:bg-secondary-600 focus:ring-secondary-500",
      outline: "border-2 border-primary-500 text-primary-500 hover:bg-primary-50",
      ghost: "text-primary-500 hover:bg-primary-50",
    },
    size: {
      sm: "px-3 py-1.5 text-sm",
      md: "px-4 py-2 text-base",
      lg: "px-6 py-3 text-lg",
    },
  },
  defaultVariants: {
    variant: "primary",
    size: "md",
  },
};

export const cardVariants = {
  base: "rounded-lg border bg-white shadow-sm",
  variants: {
    padding: {
      none: "",
      sm: "p-4",
      md: "p-6",
      lg: "p-8",
    },
    elevation: {
      flat: "shadow-none",
      low: "shadow-sm",
      medium: "shadow-md",
      high: "shadow-lg",
    },
  },
  defaultVariants: {
    padding: "md",
    elevation: "low",
  },
};

export const textVariants = {
  base: "text-neutral-900",
  variants: {
    size: {
      xs: "text-xs",
      sm: "text-sm",
      base: "text-base",
      lg: "text-lg",
      xl: "text-xl",
      "2xl": "text-2xl",
      "3xl": "text-3xl",
    },
    weight: {
      normal: "font-normal",
      medium: "font-medium",
      semibold: "font-semibold",
      bold: "font-bold",
    },
  },
  defaultVariants: {
    size: "base",
    weight: "normal",
  },
};
